"""Build an A1 and an A1 mini project for each model with Bambu Studio: Auto Orient, arrange, slice, save.

Usage: python3 shared/make-3mf.py [project folder ...]
"""
import json, os, re, subprocess, sys, tempfile
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parent.parent
APP = Path(os.environ.get('BAMBU_APP', '/Applications/BambuStudio.app')) / 'Contents'
PRESETS = APP / 'Resources/profiles/BBL'
PROJECTS = {
    'stud-fit-test': ('76460-stud-fit-test', {}),
    'great-hall-stage': ('76460-great-hall-stage', {}),
    'gothic-wall-shelf': ('76460-wall-shelf', {'wall_loops': '4', 'sparse_infill_density': '20%'}),
    'travel-case': ('76460-travel-case', {}),
}
# file suffix: machine, process and filament presets
PRINTERS = {
    'A1': ('Bambu Lab A1 0.4 nozzle', '0.20mm Standard @BBL A1', 'Bambu PLA Basic @BBL A1'),
    'A1-mini': ('Bambu Lab A1 mini 0.4 nozzle', '0.20mm Standard @BBL A1M', 'Bambu PLA Basic @BBL A1M'),
}
COMMON = {'wall_loops': '3', 'sparse_infill_density': '15%', 'enable_support': '0', 'curr_bed_type': 'Textured PEI Plate', 'brim_type': 'no_brim'}
CONFIG = 'Metadata/model_settings.config'


def preset(kind, name, **changes):
    """The CLI does not follow 'inherits', so merge the parents here."""
    data = json.loads((PRESETS / kind / f'{name}.json').read_text())
    parent = data.get('inherits')
    merged = {**(preset(kind, parent) if parent else {}), **data, **changes}
    for include in data.get('include', []):
        merged.update({k: v for k, v in json.loads((PRESETS / kind / f'{include}.json').read_text()).items() if k not in ('name', 'type', 'instantiation')})
    return merged


def clean(source, target):
    """Drop the CLI's per-object copies of the process settings; their quotes are not escaped."""
    with ZipFile(source) as old, ZipFile(target, 'w', ZIP_DEFLATED) as new:
        for name in old.namelist():
            data = old.read(name)
            if name == CONFIG:
                lines, depth = [], None
                for line in data.decode().splitlines():
                    if '<object ' in line: depth = 'object'
                    elif '<part ' in line or '</object>' in line: depth = None
                    key = re.search(r'<metadata key="([^"]+)"', line)
                    if depth == 'object' and key and key[1] not in ('name', 'extruder'): continue
                    lines.append(line)
                data = '\n'.join(lines).encode()
                ET.fromstring(data)
            new.writestr(name, data)


def bambu(*args):
    return subprocess.run([APP / 'MacOS/BambuStudio', '--debug', '2', *args], capture_output=True, text=True, timeout=1500)


def summary(path):
    with ZipFile(path) as z: root = ET.fromstring(z.read('Metadata/slice_info.config'))
    for plate in root.findall('plate'):
        m = {x.get('key'): x.get('value') for x in plate.findall('metadata')}
        s = int(m['prediction'])
        yield m['index'], f"{s//3600} h {s%3600//60:02d} min", f"{float(m['weight']):.0f} g", 'supports ' + m['support_used'], 'outside bed ' + m['outside'], [o.get('name') for o in plate.findall('object')]


def make(folder, printer):
    stem, changes = PROJECTS[folder]
    name = f'{stem}-{printer}.3mf'
    machine, process, filament = PRINTERS[printer]
    out = ROOT / folder
    stls = sorted(out.glob('*.stl'))
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        files = {}
        for kind, title, edits in (('machine', machine, {}), ('process', process, {**COMMON, **changes}),
                                   ('filament', filament, {})):
            files[kind] = t / f'{kind}.json'
            files[kind].write_text(json.dumps({**preset(kind, title, **edits), 'from': 'system', 'inherits': ''}))
        run = bambu('--datadir', t / 'data', '--load-settings', f"{files['machine']};{files['process']}",
                              '--load-filaments', files['filament'], '--orient', '1', '--arrange', '1', '--slice', '0',
                              '--outputdir', t, '--export-3mf', name, *stls)
        if run.returncode or not (t / name).exists():
            sys.exit(f'{folder}: Bambu Studio returned {run.returncode}\n{run.stdout[-3000:]}\n{run.stderr[-1500:]}')
        clean(t / name, out / name)
        # Open the saved project again with only its own settings, and slice it.
        again = bambu('--datadir', t / 'data2', '--slice', '0', '--outputdir', t, '--export-3mf', 'again.3mf', out / name)
        if again.returncode: sys.exit(f'{folder}: the saved project does not slice\n{again.stdout[-2000:]}')
        print(folder, name)
        for first, second in zip(summary(out / name), summary(t / 'again.3mf'), strict=True):
            print('  plate', *first)
            assert first == second, second


if __name__ == '__main__':
    for folder in sys.argv[1:] or PROJECTS:
        for printer in PRINTERS:
            make(Path(folder).name, printer)
