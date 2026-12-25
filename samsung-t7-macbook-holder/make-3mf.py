#!/usr/bin/env python3
"""Pack the STLs into a Bambu Studio project for the A1 mini, with the magnet pause.

Run make-holder.py first. Needs: pip install numpy trimesh
"""
from datetime import date
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import importlib.util

import trimesh

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("holder", ROOT / "make-holder.py")
holder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(holder)

# Name, plate, centre on that plate (mm). Plates sit 216 mm apart.
PARTS = [("t7-magnetic-holder.stl", 1, (90, 102)),
         ("t7-cable-cap.stl", 1, (90, 32)),
         ("magnet-fit-test.stl", 2, (90, 90))]
SIZE = f"{holder.MAGNET_D:g}x{holder.MAGNET_H:g} mm magnets"
PLATES = {1: f"Holder and cap, {SIZE}", 2: f"Test strip, {SIZE}"}
PAUSE = f"{holder.PAUSE_LAYER_TOP:.1f}"
XML = '<?xml version="1.0" encoding="UTF-8"?>\n'
CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
PROD = "http://schemas.microsoft.com/3dmanufacturing/production/2015/06"
HEAD = (f'<model unit="millimeter" xml:lang="en-US" xmlns="{CORE}" '
        f'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="{PROD}" requiredextensions="p">\n'
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n')
MODEL_REL = "http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"
RELS = "http://schemas.openxmlformats.org/package/2006/relationships"

files, resources, items, objects, rels = {}, "", "", "", ""
instances = {n: "" for n in PLATES}
for i, (name, plate, (x, y)) in enumerate(PARTS, 1):
    mesh = trimesh.load(ROOT / name)
    centre = mesh.bounds.mean(0)
    mid, oid, faces = 2 * i - 1, 2 * i, len(mesh.faces)
    path = f"3D/Objects/object_{i}.model"
    v = "".join(f'<vertex x="{a:.6f}" y="{b:.6f}" z="{c:.6f}"/>\n' for a, b, c in mesh.vertices - centre)
    f = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>\n' for a, b, c in mesh.faces)
    files[path] = (XML + HEAD + f' <resources>\n<object id="{mid}" p:UUID="000{i}0000-81cb-4c03-9d28-80fed5dfa1dc" '
                   f'type="model"><mesh><vertices>\n{v}</vertices><triangles>\n{f}</triangles></mesh></object>\n'
                   ' </resources>\n <build/>\n</model>\n')
    resources += (f'  <object id="{oid}" p:UUID="0000000{i}-61cb-4c03-9d28-80fed5dfa1dc" type="model"><components>'
                  f'<component p:path="/{path}" objectid="{mid}" p:UUID="000{i}0000-b206-40ff-9872-83e8017abed1" '
                  'transform="1 0 0 0 1 0 0 0 1 0 0 0"/></components></object>\n')
    z = mesh.extents[2] / 2
    items += (f'  <item objectid="{oid}" p:UUID="0000000{oid}-b1ec-4553-aec9-835e5b724bb4" '
              f'transform="1 0 0 0 1 0 0 0 1 {x + 216 * (plate - 1)} {y} {z:.6f}" printable="1"/>\n')
    objects += f'''  <object id="{oid}">
    <metadata key="name" value="{name}"/>
    <metadata key="extruder" value="1"/>
    <metadata face_count="{faces}"/>
    <part id="{mid}" subtype="normal_part">
      <metadata key="name" value="{name}"/>
      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>
      <metadata key="source_file" value="{name}"/>
      <mesh_stat face_count="{faces}" edges_fixed="0" degenerate_facets="0" facets_removed="0" facets_reversed="0" backwards_edges="0"/>
    </part>
  </object>
'''
    instances[plate] += f'''    <model_instance>
      <metadata key="object_id" value="{oid}"/>
      <metadata key="instance_id" value="0"/>
      <metadata key="identify_id" value="{100 + i}"/>
    </model_instance>
'''
    rels += f' <Relationship Target="/{path}" Id="rel-{i}" Type="{MODEL_REL}"/>\n'

plates = "".join(f'''  <plate>
    <metadata key="plater_id" value="{n}"/>
    <metadata key="plater_name" value="{title}"/>
    <metadata key="locked" value="false"/>
    <metadata key="filament_map_mode" value="Auto For Flush"/>
    <metadata key="filament_maps" value="1"/>
{instances[n]}  </plate>
''' for n, title in PLATES.items())
# type 1 is Bambu Studio's "Pause": it stops before printing the layer that ends at top_z.
pauses = "".join(f'''<plate>
<plate_info id="{n}"/>
<layer top_z="{PAUSE}" type="1" extruder="1" color="" extra="Insert magnets" gcode="M400 U1"/>
<mode value="SingleExtruder"/>
</plate>
''' for n in PLATES)

meta = {"Application": "BambuStudio-02.09.02.65", "CreationDate": date.today().isoformat(),
        "Title": "Samsung T7 magnetic holder for MacBook lids",
        "Description": "Remix of RedWizard's Samsung T7 External Drive Case with Cable Holder, "
                       "https://makerworld.com/en/models/183816. See README.md for the changes.",
        "License": "BY-NC-SA", "Origin": "remix"}
files["3D/3dmodel.model"] = (XML + HEAD + "".join(f' <metadata name="{k}">{v}</metadata>\n' for k, v in meta.items())
                             + f" <resources>\n{resources} </resources>\n"
                             + f' <build p:UUID="2c7c17d8-22b5-4d84-8835-1976022ea369">\n{items} </build>\n</model>\n')
files["3D/_rels/3dmodel.model.rels"] = f'{XML}<Relationships xmlns="{RELS}">\n{rels}</Relationships>\n'
files["_rels/.rels"] = (f'{XML}<Relationships xmlns="{RELS}">\n <Relationship Target="/3D/3dmodel.model" '
                        f'Id="rel-1" Type="{MODEL_REL}"/>\n</Relationships>\n')
files["[Content_Types].xml"] = (XML + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
    ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
    ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
    ' <Default Extension="png" ContentType="image/png"/>\n</Types>\n')
files["Metadata/model_settings.config"] = f"{XML}<config>\n{objects}{plates}</config>\n"
files["Metadata/project_settings.config"] = (ROOT / "source/print-settings-A1-mini.json").read_text()
files["Metadata/custom_gcode_per_layer.xml"] = (
    f'<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n{pauses}</custom_gcodes_per_layer>\n')

out = ROOT / "t7-magnetic-holder-A1-mini.3mf"
with ZipFile(out, "w", ZIP_DEFLATED) as z:
    for name in ["[Content_Types].xml"] + [n for n in files if n != "[Content_Types].xml"]:
        z.writestr(name, files[name])
print(f"{out.name}: {len(PLATES)} plates, pause before the layer that ends at {PAUSE} mm")
