#!/usr/bin/env python3
"""Pack the STLs into a Bambu Studio project for the A1 mini, with the magnet pause.

Run make-holder.py first. Needs: pip install numpy trimesh
"""
from datetime import date
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import importlib.util
import json
import math

import trimesh

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("holder", ROOT / "make-holder.py")
holder = importlib.util.module_from_spec(spec)
spec.loader.exec_module(holder)

SETTINGS = ROOT / "print-settings-A1-mini.json"   # as saved from Bambu Studio
PROJECT = "t7-two-part-holder-A1-mini.3mf"
TITLE = "Two-part Samsung T7 holder for MacBook lids"
DESCRIPTION = ("Remix of RedWizard's Samsung T7 External Drive Case with Cable Holder, "
               "https://makerworld.com/en/models/183816. See README.md for the changes.")
# Plate title, whether it pauses for magnets, and its STLs with their centres (mm).
PLATES = [
    ("Base and drive holder, 8 magnets", True, [("t7-base.stl", (50, 90)), ("t7-drive-holder.stl", (128, 90))]),
    ("Test pair, 2 magnets", True, [("test-base.stl", (78, 90)), ("test-holder.stl", (102, 90))]),
    ("Cable cap", False, [("t7-cable-cap.stl", (90, 90))]),
]
XML = '<?xml version="1.0" encoding="UTF-8"?>\n'
CORE = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
PROD = "http://schemas.microsoft.com/3dmanufacturing/production/2015/06"
HEAD = (f'<model unit="millimeter" xml:lang="en-US" xmlns="{CORE}" '
        f'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" xmlns:p="{PROD}" requiredextensions="p">\n'
        ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n')
MODEL_REL = "http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"
RELS = "http://schemas.openxmlformats.org/package/2006/relationships"

def pack(**overrides):
    assert abs(holder.PAUSE_BASE - holder.PAUSE_HOLDER) < 1e-6, "parts that share a plate need one pause height"
    pause_top = f"{holder.PAUSE_BASE:.1f}"
    files, resources, items, objects, rels = {}, "", "", "", ""
    instances = {n: "" for n in range(1, len(PLATES) + 1)}
    columns = math.ceil(math.sqrt(len(PLATES)))   # Bambu Studio's plate grid, 216 mm apart
    parts = [(n, name, at) for n, (_, _, stls) in enumerate(PLATES, 1) for name, at in stls]
    for i, (plate, name, at) in enumerate(parts, 1):
        x = at[0] + 216 * ((plate - 1) % columns)
        y = at[1] - 216 * ((plate - 1) // columns)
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
        items += (f'  <item objectid="{oid}" p:UUID="{oid:08d}-b1ec-4553-aec9-835e5b724bb4" '
                  f'transform="1 0 0 0 1 0 0 0 1 {x} {y} {z:.6f}" printable="1"/>\n')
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
''' for n, (title, _, _) in enumerate(PLATES, 1))
    # type 1 is Bambu Studio's "Pause", placed on the last layer where the pockets are open.
    pauses = "".join(f'''<plate>
<plate_info id="{n}"/>
<layer top_z="{pause_top}" type="1" extruder="1" color="" extra="Insert magnets" gcode="M400 U1"/>
<mode value="SingleExtruder"/>
</plate>
''' for n, (_, pause, _) in enumerate(PLATES, 1) if pause)

    meta = {"Application": "BambuStudio-02.09.02.65", "CreationDate": date.today().isoformat(),
            "Title": TITLE, "Description": DESCRIPTION, "License": "BY-NC-SA", "Origin": "remix"}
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
    files["Metadata/project_settings.config"] = json.dumps(json.loads(SETTINGS.read_text()) | overrides, indent=1)
    if pauses:
        files["Metadata/custom_gcode_per_layer.xml"] = (
            f'<?xml version="1.0" encoding="utf-8"?>\n<custom_gcodes_per_layer>\n{pauses}</custom_gcodes_per_layer>\n')

    out = ROOT / PROJECT
    with ZipFile(out, "w", ZIP_DEFLATED) as z:
        for name in ["[Content_Types].xml"] + [n for n in files if n != "[Content_Types].xml"]:
            z.writestr(name, files[name])
    paused = sum(pause for _, pause, _ in PLATES)
    print(f"{out.name}: {len(PLATES)} plate(s), {paused} with a pause at {pause_top} mm")


if __name__ == "__main__":
    pack()   # replaces the project, including changes saved from Bambu Studio
