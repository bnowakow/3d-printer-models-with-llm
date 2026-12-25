#!/usr/bin/env python3
"""Build the magnetic lid holder from RedWizard's Samsung T7 case.

Needs: pip install numpy scipy trimesh manifold3d shapely networkx mapbox_earcut
Output: t7-magnetic-holder.stl, t7-cable-cap.stl and magnet-fit-test.stl.
Coordinates: X = 57 mm side of the drive, Y = 85 mm side (open end at -Y),
Z = 0 is the face against the MacBook lid and the print bed.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import math

import numpy as np
import trimesh
from shapely.geometry import LineString, Polygon, box as rect

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "source/Compact_Samsung_T7_Case_With_Loop_v2.3mf"

# Change these when the magnets or their position change; everything else follows,
# including the pause in the 3MF.
MAGNET_D, MAGNET_H = 18.0, 3.0
MAGNET_SPACING = 82.0    # centre to centre, along the side edge of the lid

LAYER = 0.2
POCKET_D = MAGNET_D + 0.2    # try + 0.1 for TPU
FLOOR = 0.4                  # plastic between magnet and lid: 2 layers
# Room for the nozzle above the magnet, plus one layer that is printed after the pause.
POCKET_H = (math.ceil(round((MAGNET_H + 0.15) / LAYER, 6)) + 1) * LAYER
ROOF = 1.0                   # plastic between magnet and drive: 5 layers
BASE = max(2.4, FLOOR + POCKET_H + ROOF)
PAUSE_LAYER_TOP = FLOOR + POCKET_H   # the last layer with open pockets carries the pause
WALL = 1.2                   # plastic around a pocket

# Measured from the source mesh, in millimetres.
END_INNER = 43.8         # inside face of the closed end wall
OUTER = 31.3             # half the outer width of the case, without its strap loop
HALF_LENGTH = 46.2       # half the length of the case, without the cap
OUTER_R = 6.8            # radius of its rounded sides

LIP_ANGLE = 55           # how far the side rails wrap past vertical, degrees
SLOT_X, SLOT_Y = (4.9, 14.7), 35   # the source's cooling slots

# Both magnets sit along the +X side. The first is next to the open end; the base
# grows past the closed end when the spacing needs it.
MAGNET_X = OUTER - WALL - POCKET_D / 2
MAGNETS = [(MAGNET_X, -HALF_LENGTH + WALL + POCKET_D / 2 + d) for d in (0, MAGNET_SPACING)]
BASE_END = max(HALF_LENGTH, MAGNETS[1][1] + POCKET_D / 2 + WALL)


def read_source():
    ns = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
    meshes = []
    with ZipFile(SOURCE) as z:
        for n in (1, 2):
            root = ET.fromstring(z.read(f"3D/Objects/object_{n}.model"))
            v = [[float(e.get(a)) for a in "xyz"] for e in root.iter(ns + "vertex")]
            f = [[int(e.get(a)) for a in ("v1", "v2", "v3")] for e in root.iter(ns + "triangle")]
            meshes.append(trimesh.Trimesh(v, f))
    return meshes


def prism(shape, z0, z1):
    m = trimesh.creation.extrude_polygon(shape, z1 - z0)
    m.apply_translation([0, 0, z0])
    return m


def along_y(shape, y0, y1):
    """Extrude an X-Z outline along Y."""
    m = trimesh.creation.extrude_polygon(shape, y1 - y0)
    m.apply_transform([[1, 0, 0, 0], [0, 0, -1, y1], [0, 1, 0, 0], [0, 0, 0, 1]])
    return m


def cut(a, *b):
    return trimesh.boolean.difference([a, *b], engine="manifold")


def union(*m):
    return trimesh.boolean.union(list(m), engine="manifold")


def rounded(w, h, r, cx=0, cy=0):
    return rect(cx - w/2 + r, cy - h/2 + r, cx + w/2 - r, cy + h/2 - r).buffer(r, 32)


def chamfered(shape, z1, c=0.4):
    """Prism with a small bottom chamfer against elephant's foot."""
    return union(prism(shape, c, z1), prism(shape.buffer(-c / 2), c / 2, z1), prism(shape.buffer(-c), 0, z1))


def slot_ends(side):
    """Y range of a cooling slot. The one on the magnet side makes room for wide pockets."""
    reach = POCKET_D / 2 + WALL
    if side > 0 and MAGNET_X - reach < SLOT_X[1]:
        return max(-SLOT_Y, MAGNETS[0][1] + reach), min(SLOT_Y, MAGNETS[1][1] - reach)
    return -SLOT_Y, SLOT_Y


def pocket(x, y):
    p = trimesh.creation.cylinder(POCKET_D / 2, POCKET_H, sections=96)
    p.apply_translation([x, y, FLOOR + POCKET_H / 2])
    return p


def build():
    body, cap = read_source()
    lo, hi = body.bounds
    section = body.section(plane_origin=[0, 0, hi[2] - 3], plane_normal=[0, 0, 1])
    inner = min(section.discrete, key=lambda d: np.ptp(d[:, 0]))
    x0, x1 = inner[:, 0].min(), inner[:, 0].max()
    floor, ceil = inner[:, 1].min(), inner[:, 1].max()
    cx, half = (x0 + x1) / 2, (x1 - x0) / 2
    r = (ceil - floor) / 2
    lift = BASE - floor                      # cavity floor lands on top of the base
    centre = BASE + r
    # Lay the case on its back. Source Z becomes -Y.
    body.apply_transform([[1, 0, 0, -cx], [0, 0, -1, 0], [0, 1, 0, lift], [0, 0, 0, 1]])
    ymax, ymin = -lo[2], -hi[2]
    end_inner, outer_half = END_INNER, OUTER
    print(f"cavity {2*half:.2f} x {ceil-floor:.2f}, centre z {centre:.2f}, "
          f"outer half {outer_half:.2f}, y {ymin:.2f}..{ymax:.2f}")

    foot = rect(-outer_half, ymin, outer_half, ymax)
    long_foot = rect(-outer_half, ymin, outer_half, BASE_END)
    base = union(chamfered(foot, centre), chamfered(long_foot, BASE))
    cavity = along_y(LineString([(-(half - r), centre), (half - r, centre)]).buffer(r, 64),
                     ymin - 1, end_inner)
    # Keep the plain case outline: this drops the strap loop and cable ridges.
    keep = along_y(LineString([(-(outer_half - OUTER_R), centre), (outer_half - OUTER_R, centre)])
                   .buffer(OUTER_R, 64), ymin, ymax)
    body = trimesh.boolean.intersection([body, keep], engine="manifold")
    holder = cut(union(base, body), cavity)

    # Open the front, leaving rails that wrap over the drive's rounded sides.
    lip = half - r + r * math.cos(math.radians(LIP_ANGLE))
    holder = cut(holder, along_y(rect(-lip, centre, lip, 60), ymin - 1, end_inner))

    cutters = []
    for side in (-1, 1):
        w = SLOT_X[1] - SLOT_X[0]
        y0, y1 = slot_ends(side)
        cutters.append(prism(rounded(w, y1 - y0, 1.5, side * sum(SLOT_X) / 2, (y0 + y1) / 2), -1, BASE + 1))
    holder = cut(holder, *cutters)
    holder = cut(holder, *(pocket(x, y) for x, y in MAGNETS))

    # The cap is unchanged: only turned to the source's print orientation.
    cap.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0]))
    cap.apply_translation([-cap.bounds.mean(0)[0], -cap.bounds.mean(0)[1], -cap.bounds[0][2]])

    # Test strip: the same two pockets and base, without the case.
    width = POCKET_D + 2 * WALL
    strip = chamfered(rect(-width / 2, -(MAGNET_SPACING + width) / 2, width / 2, (MAGNET_SPACING + width) / 2), BASE)
    return holder, cap, cut(strip, *(pocket(0, y) for y in (-MAGNET_SPACING / 2, MAGNET_SPACING / 2)))


if __name__ == "__main__":
    for name, mesh in zip(("t7-magnetic-holder", "t7-cable-cap", "magnet-fit-test"), build()):
        mesh.export(ROOT / f"{name}.stl")
        m = trimesh.load(ROOT / f"{name}.stl")
        print(name, m.extents.round(2), "closed" if m.is_watertight else "OPEN",
              f"{m.volume/1000:.1f} cm3, {len(m.split(only_watertight=False))} shell(s)")
    print(f"Pause before the layer that ends at {PAUSE_LAYER_TOP:.1f} mm")
