#!/usr/bin/env python3
"""Find Play Conveyor zips downloaded from Thangs and unpack the new ones.

Lists what it finds by default; --apply unpacks new models. The zips are never
moved, changed or deleted, and an existing model folder is never overwritten.
"""
import argparse
import csv
import plistlib
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
import zlib
from pathlib import Path, PurePosixPath
from urllib.parse import urlsplit

HERE = Path(__file__).resolve().parent
WHERE_FROMS = 'com.apple.metadata:kMDItemWhereFroms'


def slug(name):
    return re.sub(r'[^a-z0-9]+', '_', name.lower()).strip('_')


def origins(path):
    """Return the URLs macOS recorded for a download, or an empty list."""
    result = subprocess.run(['/usr/bin/xattr', '-px', WHERE_FROMS, str(path)],
                            capture_output=True, text=True)
    if result.returncode:
        return []
    try:
        value = plistlib.loads(bytes.fromhex(result.stdout))
    except (ValueError, plistlib.InvalidFileException):
        return []
    return [v for v in value if isinstance(v, str)] if isinstance(value, list) else []


def from_thangs(urls):
    hosts = [urlsplit(u).hostname or '' for u in urls]
    return any(h == 'thangs.com' or h.endswith('.thangs.com') for h in hosts)


def model_id(urls):
    """Newer Thangs downloads carry the model ID in the storage path."""
    for url in urls:
        match = re.match(r'/thangs-model-archives-[^/]+/(\d+)/', urlsplit(url).path)
        if match:
            return match.group(1)
    return None


def base_name(path):
    """Drop the ' (1)' that a browser adds to a repeated download."""
    return re.sub(r' \(\d+\)$', '', path.stem)


def ignored(name):
    parts = PurePosixPath(name).parts
    return '__MACOSX' in parts or parts[-1:] == ('.DS_Store',)


def zip_contents(path):
    """Map member name to (size, CRC), refusing unsafe paths and damaged files."""
    with zipfile.ZipFile(path) as archive:
        for info in archive.infolist():
            name = PurePosixPath(info.filename)
            if name.is_absolute() or '..' in name.parts or '\\' in info.filename:
                raise ValueError(f'unsafe path in archive: {info.filename}')
        damaged = archive.testzip()
        if damaged:
            raise ValueError(f'damaged file in archive: {damaged}')
        return {i.filename: (i.file_size, i.CRC) for i in archive.infolist()
                if not i.is_dir() and not ignored(i.filename)}


def folder_contents(folder):
    return {p.relative_to(folder).as_posix(): (p.stat().st_size, zlib.crc32(p.read_bytes()))
            for p in folder.rglob('*') if p.is_file() and p.name != '.DS_Store'}


def unpack(path, names, destination):
    """Unpack beside the destination, then rename, so a failure leaves no half folder."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=destination.parent, prefix='.import-') as temporary:
        staged = Path(temporary) / 'model'
        staged.mkdir()
        with zipfile.ZipFile(path) as archive:
            for name in names:
                archive.extract(name, staged)
        staged.rename(destination)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--downloads', type=Path, default=Path.home() / 'Downloads')
    p.add_argument('--models', type=Path, default=None, help='override the model folder (for tests or custom imports)')
    p.add_argument('--generation', choices=('legacy', '2027'), default=None,
                   help='confirmed mounting generation; scans default to legacy')
    p.add_argument('--archive', action='append', default=[], metavar='ZIP',
                   help='exact ZIP filename in Downloads; repeat for selected archives')
    p.add_argument('--catalog', type=Path, default=HERE / 'catalog.tsv')
    p.add_argument('--apply', action='store_true', help='unpack the new models')
    args = p.parse_args()
    if not args.downloads.is_dir():
        p.error(f'Downloads folder missing: {args.downloads}')
    explicit_generation = args.generation is not None
    custom_models = args.models is not None
    args.generation = args.generation or 'legacy'
    if args.generation == '2027' and not args.archive:
        p.error('2027 imports require --archive ZIP for each confirmed new-generation download')
    if any(Path(name).name != name or not name.lower().endswith('.zip') for name in args.archive):
        p.error('--archive requires an exact ZIP filename in Downloads')
    unpacked = args.downloads / 'Play Conveyor'
    if args.generation == '2027':
        unpacked = unpacked / '2027'
    if args.models is None:
        args.models = HERE / 'models' / args.generation

    with args.catalog.open(newline='') as handle:
        rows = [(r[0], r[1]) for r in csv.reader(handle, delimiter='\t') if r]
    by_id = {number: name for name, number in rows if number}
    by_slug = {slug(name): name for name, _ in rows}

    found, unknown, problems = {}, [], []
    candidates = [args.downloads / name for name in args.archive] if args.archive else list(args.downloads.glob('*.zip'))
    if any(not path.is_file() for path in candidates):
        p.error('one or more selected ZIPs are missing')
    for path in candidates:
        urls = origins(path)
        if not from_thangs(urls):
            continue
        name = by_id.get(model_id(urls)) or by_slug.get(slug(base_name(path)))
        if name:
            found.setdefault(name, []).append(path)
        else:
            unknown.append(path)

    counts = dict.fromkeys(('new', 'current', 'changed'), 0)
    for name, paths in sorted(found.items()):
        # The newest download is the one that counts; older copies are ignored.
        paths.sort(key=lambda x: x.stat().st_mtime, reverse=True)
        path = paths[0]
        try:
            contents = zip_contents(path)
            if not contents:
                raise ValueError('archive is empty')
            folder = base_name(path)
            targets = []
            for parent in (unpacked, args.models):
                match = [x for x in parent.iterdir() if x.is_dir() and slug(x.name) == slug(name)] \
                    if parent.is_dir() else []
                targets.append(match[0] if match else parent / folder)
            missing = [t for t in targets if not t.exists()]
            differs = [t for t in targets if t.exists() and folder_contents(t) != contents]
            if differs:
                counts['changed'] += 1
                print(f'CHANGED  {name}: {path.name} differs from {", ".join(map(str, differs))}')
                continue
            if not missing:
                counts['current'] += 1
                print(f'current  {name}' + (f' ({len(paths)} zips)' if len(paths) > 1 else ''))
                continue
            counts['new'] += 1
            print(f'NEW      {name}: {path.name}')
            for target in missing:
                if args.apply:
                    if not (explicit_generation or custom_models):
                        print('STOP: specify --generation after verifying mounting compatibility', file=sys.stderr)
                        return 2
                    unpack(path, contents, target)
                print(f'         {"unpacked to" if args.apply else "would unpack to"} {target}')
        except (OSError, ValueError, RuntimeError, zipfile.BadZipFile) as error:
            problems.append(f'{path.name}: {error}')

    for path in sorted(unknown):
        print(f'UNKNOWN  {path.name}: from Thangs, but not in catalog.tsv')
    for problem in problems:
        print(f'FAILED   {problem}', file=sys.stderr)
    print(f'{counts["new"]} new, {counts["current"]} current, {counts["changed"]} changed, '
          f'{len(unknown)} unknown, {len(problems)} failed')
    if counts['new'] and not args.apply:
        print('Nothing was written. Run again with --apply to unpack the new models.')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
