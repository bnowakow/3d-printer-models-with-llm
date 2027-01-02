#!/usr/bin/env python3
"""Combine the owned Bambu 3MF source projects, preserving their plates."""
from __future__ import annotations

import argparse
import copy
import math
import json
import re
import uuid
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
CORE = 'http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
PROD = 'http://schemas.microsoft.com/3dmanufacturing/production/2015/06'
REL = 'http://schemas.openxmlformats.org/package/2006/relationships'
ET.register_namespace('', CORE)
ET.register_namespace('p', PROD)


def metadata(node, key, value=None):
    for entry in node.findall('metadata'):
        if entry.get('key') == key:
            if value is not None:
                entry.set('value', str(value))
            return entry.get('value')
    if value is not None:
        ET.SubElement(node, 'metadata', key=key, value=str(value))
    return None


def xml(node):
    return ET.tostring(node, encoding='utf-8', xml_declaration=True)


def variant_name(source):
    """Name one of several ready-to-print projects in the same model folder."""
    variant = source.stem.split('Ready to Print - ')[-1]
    return next((word for word in ('Sliding', 'Fixed') if word in variant), variant)


def build_group(sources, output):
    first = zipfile.ZipFile(sources[0])
    model = ET.fromstring(first.read('3D/3dmodel.model'))
    settings = ET.fromstring(first.read('Metadata/model_settings.config'))
    resources = model.find(f'{{{CORE}}}resources')
    build = model.find(f'{{{CORE}}}build')
    resources.clear()
    build.clear()
    settings.clear()
    relationships = ET.Element(f'{{{REL}}}Relationships')
    copied = {}
    next_mesh = 1
    plate_rows = []
    next_id = 2
    next_plate = 1
    next_identify = 1
    target_columns = math.ceil(math.sqrt(sum(
        len(ET.fromstring(zipfile.ZipFile(p).read('Metadata/model_settings.config')).findall('plate'))
        for p in sources)))
    with zipfile.ZipFile(output, 'w', compression=zipfile.ZIP_DEFLATED) as result:
        for project_index, source in enumerate(sources, 1):
            with zipfile.ZipFile(source) as archive:
                original = ET.fromstring(archive.read('3D/3dmodel.model'))
                config = ET.fromstring(archive.read('Metadata/model_settings.config'))
                id_map = {}
                prefix = f's{project_index}_'
                path_map = {}
                for obj in original.find(f'{{{CORE}}}resources'):
                    old_id = obj.get('id')
                    new_id = next_id
                    next_id += 1
                    id_map[old_id] = new_id
                    node = copy.deepcopy(obj)
                    node.set('id', str(new_id))
                    for component in node.findall(f'.//{{{CORE}}}component'):
                        old_path = component.get(f'{{{PROD}}}path')
                        if old_path:
                            if old_path not in path_map:
                                path_map[old_path] = f'/3D/Objects/object_{next_mesh}.model'
                                next_mesh += 1
                            new_path = path_map[old_path]
                            component.set(f'{{{PROD}}}path', new_path)
                            copied[new_path.lstrip('/')] = archive.read(old_path.lstrip('/'))
                    resources.append(node)
                for obj in config.findall('object'):
                    node = copy.deepcopy(obj)
                    node.set('id', str(id_map[obj.get('id')]))
                    metadata(node, 'name', source.parent.name.replace('_', ' ') + ' — ' +
                             (metadata(node, 'name') or 'model'))
                    settings.append(node)
                plates = config.findall('plate')
                source_columns = math.ceil(math.sqrt(len(plates)))
                source_start_plate = next_plate
                instance_plates = {}
                for local_number, plate in enumerate(plates, 1):
                    node = copy.deepcopy(plate)
                    name = source.parent.name.replace('_', ' ')
                    if len(list(source.parent.glob('*Ready to Print*.3mf'))) > 1:
                        name += ' — ' + variant_name(source)
                    if len(plates) > 1:
                        name += f' {local_number} of {len(plates)}'
                    metadata(node, 'plater_id', next_plate)
                    metadata(node, 'plater_name', name)
                    for entry in node.findall('metadata'):
                        if entry.get('key') in ('thumbnail_file', 'thumbnail_no_light_file', 'top_file', 'pick_file'):
                            old_path = entry.get('value')
                            if old_path in archive.namelist():
                                new_path = f'Metadata/{prefix}{Path(old_path).name}'
                                copied[new_path] = archive.read(old_path)
                                entry.set('value', new_path)
                    for instance in node.findall('model_instance'):
                        old_object = next(v.get('value') for v in instance.findall('metadata')
                                          if v.get('key') == 'object_id')
                        instance_id = next(v.get('value') for v in instance.findall('metadata')
                                           if v.get('key') == 'instance_id')
                        instance_plates[(old_object, int(instance_id))] = (local_number - 1, next_plate - 1)
                        for item in instance.findall('metadata'):
                            if item.get('key') == 'object_id':
                                item.set('value', str(id_map[item.get('value')]))
                            elif item.get('key') == 'identify_id':
                                item.set('value', str(next_identify))
                                next_identify += 1
                    settings.append(node)
                    plate_rows.append((next_plate, name, source.relative_to(HERE)))
                    next_plate += 1
                occurrences = {}
                for item in original.find(f'{{{CORE}}}build'):
                    old_object = item.get('objectid')
                    instance_id = occurrences.get(old_object, 0)
                    occurrences[old_object] = instance_id + 1
                    source_plate, target_plate = instance_plates[(old_object, instance_id)]
                    source_col, source_row = source_plate % source_columns, source_plate // source_columns
                    target_col, target_row = target_plate % target_columns, target_plate // target_columns
                    node = copy.deepcopy(item)
                    node.set('objectid', str(id_map[old_object]))
                    transform = [float(v) for v in node.get('transform').split()]
                    transform[9] += (target_col - source_col) * 307.2
                    transform[10] += (source_row - target_row) * 307.2
                    node.set('transform', ' '.join(f'{v:.9g}' for v in transform))
                    build.append(node)
                for assembly in config.findall('assemble'):
                    node = copy.deepcopy(assembly)
                    for item in node.findall('assemble_item'):
                        item.set('object_id', str(id_map[item.get('object_id')]))
                    settings.append(node)
        for index, (path, data) in enumerate(sorted(copied.items()), 1):
            result.writestr(path, data)
            if path.endswith('.model'):
                ET.SubElement(relationships, f'{{{REL}}}Relationship',
                              Target='/' + path, Id=f'rel-{index}',
                              Type='http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel')
        for path in ('[Content_Types].xml', '_rels/.rels',
                     'Metadata/project_settings.config', 'Metadata/slice_info.config'):
            result.writestr(path, first.read(path))
        ET.register_namespace('', REL)
        result.writestr('3D/_rels/3dmodel.model.rels', xml(relationships))
        ET.register_namespace('', CORE)
        result.writestr('3D/3dmodel.model', xml(model))
        result.writestr('Metadata/model_settings.config', xml(settings))
    first.close()
    print(f'Created {output}: {len(sources)} source projects, '
          f'{len(plate_rows)} named plates, {next_id - 2} objects')
    return plate_rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--generation', choices=('legacy', '2027'), default='legacy')
    parser.add_argument('--list-only', action='store_true', help='list sources without writing drafts')
    args = parser.parse_args()
    sources = []
    for folder in sorted((HERE / 'models' / args.generation).iterdir()):
        if folder.is_dir():
            sources += [p for p in sorted(folder.glob('*.3mf'))
                        if 'ready to print' in p.name.lower()]
    if args.list_only:
        print(f'{args.generation}: {len(sources)} ready-to-print source projects')
        for source in sources:
            print(source.relative_to(HERE))
        return
    if not sources:
        raise SystemExit(f'No printable projects in generation {args.generation}')
    if args.generation == 'legacy' and len(sources) < 17:
        raise SystemExit(f'Expected at least 17 legacy source projects, found {len(sources)}')
    groups = [[]]
    plate_count = 0
    for source in sources:
        with zipfile.ZipFile(source) as archive:
            count = len(ET.fromstring(archive.read('Metadata/model_settings.config')).findall('plate'))
        if groups[-1] and plate_count + count > 30:
            groups.append([])
            plate_count = 0
        groups[-1].append(source)
        plate_count += count
    rows = []
    for number, group in enumerate(groups, 1):
        prefix = 'Play Conveyor' if args.generation == 'legacy' else 'Play Conveyor 2027'
        output = HERE / f'{prefix} - Part {number}.3mf'
        rows += [(output.name, *row) for row in build_group(group, output)]
    map_name = 'plate-map.md' if args.generation == 'legacy' else 'plate-map-2027.md'
    (HERE / map_name).write_text('# Play Conveyor plate map\n\n'
        '| Project | Plate | Name | Source 3MF |\n| --- | ---: | --- | --- |\n' +
        ''.join(f'| `{project}` | {i} | {name} | `{source}` |\n'
                for project, i, name, source in rows))


if __name__ == '__main__':
    main()
