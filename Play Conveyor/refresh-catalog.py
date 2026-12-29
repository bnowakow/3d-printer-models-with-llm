#!/usr/bin/env python3
"""Rebuild the Play Conveyor download checklist from the local extraction."""
import argparse
import csv
import html
import re
import zipfile
from pathlib import Path
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
DEFAULT_DOWNLOADS = Path.home() / 'Downloads' / 'Play Conveyor'

def slug(name):
    return re.sub(r'[^a-z0-9]+', '_', name.lower()).strip('_')

def category(name):
    n = name.lower()
    if 'cable' in n: return 'cable'
    if 'container' in n or 'crate' in n or 'cabinet' in n: return 'container'
    if 'rail' in n or 'spacer' in n or 'frame' in n or 'tile' in n: return 'rail'
    if 'shelf' in n: return 'shelf'
    if 'pot' in n or 'greenhouse' in n: return 'pot'
    if 'hook' in n or 'holder' in n or 'gripper' in n: return 'hook'
    return 'other'

def icon(kind):
    shapes = {
      'container': '<rect x="55" y="69" width="130" height="84" rx="8"/><path d="M55 92h130M75 110h90"/>',
      'cable': '<path d="M55 77h52q34 0 34 31t-34 31H82m0-14v28m-15-28v28M141 108h25v-20m0 40v-20"/>',
      'rail': '<path d="M47 75h146v20H47zM47 124h146v20H47zM69 95v29m102-29v29"/>',
      'shelf': '<path d="M52 72v91m0-28h142v18H52m117-18V72"/>',
      'pot': '<path d="M65 89h110l-16 70H81zM60 88h120M119 88V49m0 28q-39-5-39-29 31 0 39 29m0-12q5-23 36-25-3 25-36 25"/>',
      'hook': '<path d="M91 48v79q0 37 34 37t34-33v-10M70 48h42"/>',
      'other': '<path d="M61 70h118v89H61zM80 89h80v50H80z"/>',
    }
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 200" role="img"><rect width="240" height="200" rx="20" fill="#eff5f8"/><g fill="none" stroke="#236681" stroke-width="8" stroke-linecap="round" stroke-linejoin="round">{shapes[kind]}</g></svg>\n'

def model_preview(folder, images):
    """Extract a real Bambu plate thumbnail from a local ready-to-print project."""
    projects = sorted(folder.glob('*.3mf'), key=lambda p: (
        'ready to print' not in p.name.lower(),
        'sliding' in p.name.lower(), p.name.lower()))
    for project in projects:
        if 'assembly view only' in project.name.lower():
            continue
        try:
            with zipfile.ZipFile(project) as archive:
                names = archive.namelist()
                candidates = [n for n in names if re.fullmatch(r'Metadata/plate_\d+\.png', n)]
                candidates += [n for n in names if n.lower().endswith(('thumbnail.png', 'cover.png'))]
                if candidates:
                    destination = images / 'previews' / (slug(folder.name) + '.png')
                    destination.parent.mkdir(exist_ok=True)
                    destination.write_bytes(archive.read(candidates[0]))
                    return f'catalog-images/previews/{destination.name}'
        except (OSError, zipfile.BadZipFile, KeyError):
            continue
    return None

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--downloads', type=Path, default=DEFAULT_DOWNLOADS)
    args = p.parse_args()
    if not args.downloads.is_dir(): p.error(f'Extraction folder missing: {args.downloads}')
    rows = list(csv.reader((HERE / 'catalog.tsv').open(), delimiter='\t'))
    folders = [x for x in args.downloads.iterdir() if x.is_dir()]
    local = {slug(x.name): x for x in folders}
    images = HERE / 'catalog-images'; images.mkdir(exist_ok=True)
    lines = ['# Play Conveyor', '', 'Catalog checked against [Play Conveyor on Thangs](https://thangs.com/designer/Play%20Conveyor) (both pages) on 2026-12-29. **Downloaded** means a matching extracted folder exists locally; **not downloaded** means it was absent from that folder. This does not verify account purchases, membership rights, or what may be stored elsewhere.', '', f'Local extraction: `{args.downloads}`. The model previews below are extracted from local 3MF files and committed with this catalog so they render on GitHub. Run `make play-conveyor` to regenerate them after changing the local downloads.', '', '## Downloaded locally', '', '| Preview | Model and Thangs page | Local files |', '| --- | --- | --- |']
    missing = []
    used = set()
    for name, model_id in rows:
        key = slug(name)
        folder = local.get(key)
        url = ('https://thangs.com/designer/Play%20Conveyor/3d-model/' + quote(name, safe='') + '-' + model_id) if model_id else 'https://thangs.com/designer/Play%20Conveyor/2'
        kind = category(name)
        (images / f'{kind}.svg').write_text(icon(kind))
        preview = f'![Illustrative {kind} icon](catalog-images/{kind}.svg)'
        if folder:
            actual = model_preview(folder, images)
            if actual:
                preview += f'<br>![Actual preview of {html.escape(name)}]({actual})'
            used.add(key)
            files = sorted(x for x in folder.iterdir() if x.is_file())
            file_list = '<br>'.join(f'`{html.escape(x.name)}`' for x in files)
            lines.append(f'| {preview} | [{name}]({url}) | `{folder.name}/`<br>{file_list} |')
        else: missing.append((preview, name, url))
    lines += ['', f'## Not downloaded locally ({len(missing)})', '', '| Preview | Model on Thangs |', '| --- | --- |']
    lines += [f'| {preview} | [{name}]({url}) |' for preview,name,url in missing]
    extras = [x for x in folders if slug(x.name) not in used]
    if extras:
        lines += ['', '## Additional local folders', '', 'These folders did not match the first catalog page and need a separate model page check:', '']
        lines += [f'- `{x.name}/` ({len(list(x.iterdir()))} entries)' for x in extras]
    lines += ['', '## Refresh', '', 'Run `make play-conveyor` from the repository root after changing the extracted files. The Thangs catalog in `catalog.tsv` is a dated snapshot; add newly published names and model IDs there before refreshing.', '']
    (HERE / 'CATALOG.md').write_text('\n'.join(lines))
    print(f'{len(rows)-len(missing)} matching downloads, {len(missing)} absent, {len(extras)} additional local folders')

if __name__ == '__main__': main()
