#!/usr/bin/env python3
"""Run import-downloads.py on made-up zips in a temporary folder."""
import os
import plistlib
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

SCRIPT = Path(__file__).resolve().with_name('import-downloads.py')
ARCHIVE = 'https://storage.googleapis.com/thangs-model-archives-production/{}/x/y.zip?sig=1'


@unittest.skipUnless(sys.platform == 'darwin', 'download origins are a macOS feature')
class ImportTest(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        root = Path(temporary.name)
        self.downloads, self.models = root / 'Downloads', root / 'models'
        self.downloads.mkdir()
        self.catalog = root / 'catalog.tsv'
        self.catalog.write_text('Click Pot - Cargo Attachment\t111\nFidget Boba\t\n')

    def zip(self, name, files, origin='https://thangs.com/', number=None, age=0):
        path = self.downloads / name
        with zipfile.ZipFile(path, 'w') as archive:
            for member, text in files.items():
                archive.writestr(member, text)
        urls = ([ARCHIVE.format(number)] if number else []) + [origin]
        subprocess.run(['/usr/bin/xattr', '-wx', 'com.apple.metadata:kMDItemWhereFroms',
                        plistlib.dumps(urls, fmt=plistlib.FMT_BINARY).hex(), str(path)], check=True)
        os.utime(path, (1e9 - age, 1e9 - age))
        return path

    def run_script(self, *extra):
        return subprocess.run([sys.executable, str(SCRIPT), '--downloads', str(self.downloads),
                               '--models', str(self.models), '--catalog', str(self.catalog), *extra],
                              capture_output=True, text=True)

    def test_new_then_current(self):
        source = self.zip('Click_Pot_-_Cargo_Attachment.zip', {'a.3mf': 'a', '__MACOSX/a': 'x'})
        before = source.read_bytes()
        self.assertIn('1 new', self.run_script().stdout)
        self.assertFalse(self.models.exists())
        self.assertIn('1 new', self.run_script('--apply').stdout)
        for parent in (self.models, self.downloads / 'Play Conveyor'):
            folder = parent / 'Click_Pot_-_Cargo_Attachment'
            self.assertEqual([x.name for x in folder.iterdir()], ['a.3mf'])
            self.assertEqual(sorted(x.name for x in parent.iterdir()), [folder.name])
        self.assertEqual(source.read_bytes(), before)
        self.assertIn('0 new, 1 current', self.run_script('--apply').stdout)

    def test_model_id_wins_over_file_name(self):
        self.zip('2543952.zip', {'a.3mf': 'a'}, number=111)
        self.assertIn('NEW      Click Pot', self.run_script().stdout)

    def test_repeat_download_uses_newest_and_never_overwrites(self):
        self.zip('Click_Pot_-_Cargo_Attachment.zip', {'a.3mf': 'old'}, age=100)
        self.run_script('--apply')
        self.zip('Click_Pot_-_Cargo_Attachment (1).zip', {'a.3mf': 'new'})
        result = self.run_script('--apply')
        self.assertIn('CHANGED', result.stdout)
        self.assertEqual(
            (self.models / 'Click_Pot_-_Cargo_Attachment/a.3mf').read_text(), 'old')

    def test_other_sites_and_unknown_models_are_not_unpacked(self):
        self.zip('Fidget_Boba.zip', {'a': 'a'}, origin='https://notthangs.com/')
        self.zip('Something_Else.zip', {'a': 'a'})
        result = self.run_script('--apply')
        self.assertIn('0 new, 0 current, 0 changed, 1 unknown', result.stdout)
        self.assertFalse(self.models.exists())

    def test_unsafe_path_is_refused(self):
        self.zip('Fidget_Boba.zip', {'../../evil': 'a'})
        result = self.run_script('--apply')
        self.assertEqual(result.returncode, 1)
        self.assertIn('unsafe path', result.stderr)
        self.assertFalse(self.models.exists())


if __name__ == '__main__':
    unittest.main()
