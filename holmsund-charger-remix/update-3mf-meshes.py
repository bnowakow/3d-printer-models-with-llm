"""Replace generated meshes in the Bambu project while retaining plate settings."""
import importlib.util
import os
import re
import zipfile
from pathlib import Path

root = Path(__file__).parent
spec = importlib.util.spec_from_file_location('remix', root / 'make-remix.py')
remix = importlib.util.module_from_spec(spec)
spec.loader.exec_module(remix)

parts = {
    1: (4, remix.combine((remix.clipped_source(), remix.socket_mesh()))),
    2: (2, remix.downward_fin()),
    3: (8, remix.side_brace('left')),
    4: (6, remix.side_brace('right')),
    5: (10, remix.wall_fin()),
}


def mesh_xml(vertices, triangles, center):
    return ('<vertices>\n' + ''.join(
        '     <vertex x="%.8g" y="%.8g" z="%.8g"/>\n' %
        tuple(a-b for a,b in zip(p,center)) for p in vertices) +
        '    </vertices>\n    <triangles>\n' + ''.join(
        '     <triangle v1="%d" v2="%d" v3="%d"/>\n' % t
        for t in triangles) + '    </triangles>')


centers = {}
for index, (_, (vertices, triangles)) in parts.items():
    centers[index] = tuple((min(p[k] for p in vertices) +
                            max(p[k] for p in vertices))/2 for k in range(3))

project = root / 'holmsund-charger-A1-mini.3mf'
temporary = project.with_suffix('.tmp')
with zipfile.ZipFile(project) as src, zipfile.ZipFile(temporary, 'w') as dst:
    for item in src.infolist():
        data = src.read(item.filename)
        match = re.fullmatch(r'3D/Objects/object_(\d).model', item.filename)
        if match and int(match.group(1)) in parts:
            index = int(match.group(1))
            _, (vertices, triangles) = parts[index]
            xml = data.decode()
            xml, n = re.subn(r'<vertices>.*?</vertices>\s*<triangles>.*?</triangles>',
                             mesh_xml(vertices, triangles, centers[index]), xml,
                             flags=re.S)
            assert n == 1, item.filename
            data = xml.encode()
        elif item.filename == 'Metadata/model_settings.config':
            xml = data.decode()
            for index, (object_id, (_, triangles)) in parts.items():
                pattern = rf'(<object id="{object_id}">.*?</object>)'
                block = re.search(pattern, xml, re.S).group(1)
                block = re.sub(r'face_count="\d+"',
                               f'face_count="{len(triangles)}"', block)
                for axis, value in zip('xyz', centers[index]):
                    block = re.sub(rf'(key="source_offset_{axis}" value=")[^"]+',
                                   rf'\g<1>{value}', block)
                xml = xml.replace(re.search(pattern, xml, re.S).group(1), block)
            data = xml.encode()
        dst.writestr(item, data)
os.replace(temporary, project)
