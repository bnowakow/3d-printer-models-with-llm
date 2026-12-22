"""Refresh model meshes in the user's Auto Oriented six-plate Bambu project.

The native Bambu layout template records actual Auto Orient results, pairings,
printer/process settings and the user's strength settings. All replacement meshes
must retain their original bounding boxes; check the sliced output after edits.
"""
import json
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from xml.etree import ElementTree as ET
ROOT=Path(__file__).parent
TEMPLATE=ROOT/'source/auto-oriented-layout.3mf'
OUT=ROOT/'11380-wall-mount-A1-mini.3mf'
SOURCES=[
 '11380-front-stand.3mf','11380-rear-stand.3mf',
 '11380-connector-rail-front-half.3mf','11380-connector-rail-front-half.3mf',
 '11380-connector-rail-rear-half.3mf','11380-connector-rail-rear-half.3mf',
 '11380-wall-arm.3mf','11380-wall-arm-extension.3mf',
 '11380-wall-arm.3mf','11380-wall-arm-extension.3mf',
 '11380-wall-arm.3mf','11380-wall-arm-extension.3mf',
 '11380-wall-arm.3mf','11380-wall-arm-extension.3mf',
]
NS='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
ET.register_namespace('',NS)
ET.register_namespace('p','http://schemas.microsoft.com/3dmanufacturing/production/2015/06')
with ZipFile(TEMPLATE) as z:entries={n:z.read(n) for n in z.namelist()}
object_bounds={}
for i,source in enumerate(SOURCES,1):
 with ZipFile(ROOT/source) as z:src=ET.fromstring(z.read('3D/3dmodel.model'))
 mesh=src.find('.//{%s}mesh'%NS)
 vertices=mesh.find('{%s}vertices'%NS)
 coords=[{a:float(v.get(a)) for a in 'xyz'} for v in vertices]
 center={a:(min(v[a] for v in coords)+max(v[a] for v in coords))/2 for a in 'xyz'}
 object_bounds[2*i]={a:(min(v[a] for v in coords)-center[a],max(v[a] for v in coords)-center[a]) for a in 'xyz'}
 for vertex,coord in zip(vertices,coords):
  for axis in 'xyz':vertex.set(axis,f'{coord[axis]-center[axis]:.6f}')
 name=f'3D/Objects/object_{i}.model'
 native=ET.fromstring(entries[name])
 existing=native.find('.//{%s}mesh'%NS)
 assert existing is not None, name
 parent=native.find('.//{%s}object'%NS)
 parent.remove(existing);parent.append(mesh)
 entries[name]=ET.tostring(native,encoding='utf-8',xml_declaration=True)
# The shortened extension occupies less Z after Auto Orient. Re-seat every
# object on the bed while retaining the user's XY plate layout and rotation.
model=ET.fromstring(entries['3D/3dmodel.model'])
for item in model.findall('.//{%s}item'%NS):
 bounds=object_bounds[int(item.get('objectid'))]
 tr=[float(x) for x in item.get('transform').split()]
 min_z=sum(min(tr[2+3*i]*bounds[axis][0],tr[2+3*i]*bounds[axis][1]) for i,axis in enumerate('xyz'))+tr[11]
 tr[11]-=min_z
 item.set('transform',' '.join(f'{v:.9g}' for v in tr))
entries['3D/3dmodel.model']=ET.tostring(model,encoding='utf-8',xml_declaration=True)
# Keep changes as custom project settings when Bambu Studio opens and saves it.
config=json.loads(entries['Metadata/project_settings.config'])
config.update(wall_loops='6',sparse_infill_density='35%',sparse_infill_pattern='gyroid',skeleton_infill_density='35%',skin_infill_density='35%',top_shell_layers='4',bottom_shell_layers='3',enable_support='0',support_type='tree(auto)',support_on_build_plate_only='0')
config['different_settings_to_system']=['skeleton_infill_density;skin_infill_density;sparse_infill_density;sparse_infill_pattern;wall_loops','','']
entries['Metadata/project_settings.config']=json.dumps(config,indent=2).encode()
with ZipFile(OUT,'w',ZIP_DEFLATED) as z:
 for name,data in entries.items():z.writestr(name,data)
print(OUT)
