#!/usr/bin/env python3
"""Build the two-part T7 holder: a taped base and a drive holder, joined by magnets.

The drive holder is based on RedWizard's Samsung T7 case, see LICENSE.md.
Needs: pip install numpy scipy trimesh manifold3d shapely networkx mapbox_earcut
Output: t7-base.stl, t7-drive-holder.stl, t7-cable-cap.stl, and
test-base.stl with test-holder.stl: one magnet and one peg of each part.
Coordinates: X = 57 mm side of the drive, Y = 85 mm side (open end at -Y).
Z = 0 is the print bed: the lid side of the base, and the base side of the holder.
"""
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import ZipFile
import math

import numpy as np
import trimesh
from shapely.geometry import LineString, Point, box as rect

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "not-working/source/Compact_Samsung_T7_Case_With_Loop_v2.3mf"

# Eight magnets, four in each part. Change these to use others.
MAGNET_D, MAGNET_H = 10.0, 1.0
LAYER = 0.2
POCKET_D = MAGNET_D + 0.2
# Room for the nozzle above the magnet, plus one layer that is printed after the pause.
POCKET_H = (math.ceil(round((MAGNET_H + 0.15) / LAYER, 6)) + 1) * LAYER
WALL = 1.2               # plastic around a pocket

# Command strips, small: 46 x 16 mm. Measure yours, tab included.
STRIP_W, STRIP_L, STRIP_TAB = 16.0, 46.0, 12.0
INSET_H = 0.6            # shallower than the strip, so that the strip touches the lid
STRIP_X = 10.5           # centre of each strip, either side of the middle

# Base: solid, pocket, thin roof facing the holder.
BASE_FLOOR, BASE_ROOF = 0.4, 0.4   # same floor as the holder, so both pause at one height
BASE_T = BASE_FLOOR + POCKET_H + BASE_ROOF
PEG_D, PEG_H = 5.0, 1.5
PEGS = [(x, y) for x in (-25, 25) for y in (-20, 20)]

# Holder: thin floor facing the base, pocket, roof under the drive.
HOLDER_FLOOR, HOLDER_ROOF = 0.4, 0.6
HOLDER_T = HOLDER_FLOOR + POCKET_H + HOLDER_ROOF
HOLE_D, HOLE_H = PEG_D + 0.5, PEG_H + 0.3

# Cable cap: added to RedWizard's plug on every side. Chosen from prototypes/.
CAP_EXTRA = 0.15
CAP_DOTS = 1             # dots on the end of the plug that faces the drive
PLUG_Z = (2.6, 7.2)      # the plug, above the flange
PLUG_HALF, PLUG_R = 24.5, 4.4   # original plug: 57.8 x 8.8 mm with round ends
LEAD_IN = 1.4            # the plug tapers to its original size over this length

# The last layer with open pockets carries the pause.
PAUSE_BASE = BASE_FLOOR + POCKET_H
PAUSE_HOLDER = HOLDER_FLOOR + POCKET_H

# Measured from the source mesh, in millimetres.
END_INNER = 43.8         # inside face of the closed end wall
OUTER = 31.3             # half the outer width of the case, without its strap loop
HALF_LENGTH = 46.2       # half the length of the case, without the cap
OUTER_R = 6.8            # radius of its rounded sides
LIP_ANGLE = 55           # how far the side rails wrap past vertical, degrees
SLOT_X, SLOT_Y = (4.9, 14.7), 35   # the source's cooling slots

REACH = POCKET_D / 2 + WALL
MAGNETS = [(x, y) for x in (REACH - OUTER, OUTER - REACH) for y in (REACH - HALF_LENGTH, HALF_LENGTH - REACH)]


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


def disc(d, z0, z1, x=0, y=0):
    m = trimesh.creation.cylinder(d / 2, z1 - z0, sections=96)
    m.apply_translation([x, y, (z0 + z1) / 2])
    return m


def peg(x, y):
    """Peg with a tapered tip, sunk into the base so that the two fuse."""
    tip = trimesh.creation.cone(PEG_D / 2 + 0.4, PEG_D / 2 + 0.4, sections=96)
    tip.apply_translation([x, y, BASE_T + PEG_H - 0.8])
    shaft = disc(PEG_D, BASE_T - 0.4, BASE_T + PEG_H, x, y)
    top = disc(PEG_D, BASE_T - 0.4, BASE_T + PEG_H - 0.4, x, y)
    return union(top, trimesh.boolean.intersection([shaft, tip], engine="manifold"))


def base_part():
    plate = chamfered(rounded(2 * OUTER, 2 * HALF_LENGTH, 2), BASE_T)
    plate = union(plate, *(peg(*p) for p in PEGS))
    # Insets run out through the short ends, so the pull tabs stay reachable.
    length = STRIP_L - STRIP_TAB + 1
    insets = [prism(rect(x - STRIP_W / 2 - 0.3, y0, x + STRIP_W / 2 + 0.3, y1), -1, INSET_H)
              for x in (-STRIP_X, STRIP_X)
              for y0, y1 in ((HALF_LENGTH - length, HALF_LENGTH + 5), (-HALF_LENGTH - 5, length - HALF_LENGTH))]
    return cut(plate, *insets, *(disc(POCKET_D, BASE_FLOOR, PAUSE_BASE, x, y) for x, y in MAGNETS))


def holder_part():
    body, cap = read_source()
    lo, hi = body.bounds
    section = body.section(plane_origin=[0, 0, hi[2] - 3], plane_normal=[0, 0, 1])
    inner = min(section.discrete, key=lambda d: np.ptp(d[:, 0]))
    x0, x1 = inner[:, 0].min(), inner[:, 0].max()
    floor, ceil = inner[:, 1].min(), inner[:, 1].max()
    half, r = (x1 - x0) / 2, (ceil - floor) / 2
    centre = HOLDER_T + r
    ymin, ymax = -HALF_LENGTH, HALF_LENGTH
    # Lay the case on its back, with its drive pocket on top of the magnet floor.
    body.apply_transform([[1, 0, 0, -(x0 + x1) / 2], [0, 0, -1, 0], [0, 1, 0, HOLDER_T - floor], [0, 0, 0, 1]])
    keep = along_y(LineString([(-(OUTER - OUTER_R), centre), (OUTER - OUTER_R, centre)]).buffer(OUTER_R, 64), ymin, ymax)
    body = trimesh.boolean.intersection([body, keep], engine="manifold")
    cavity = along_y(LineString([(-(half - r), centre), (half - r, centre)]).buffer(r, 64), ymin - 1, END_INNER)
    holder = cut(union(chamfered(rect(-OUTER, ymin, OUTER, ymax), centre), body), cavity)
    # Open the front, leaving rails that wrap over the drive's rounded sides.
    lip = half - r + r * math.cos(math.radians(LIP_ANGLE))
    holder = cut(holder, along_y(rect(-lip, centre, lip, 60), ymin - 1, END_INNER))
    slots = [prism(rounded(SLOT_X[1] - SLOT_X[0], 2 * SLOT_Y, 1.5, s * sum(SLOT_X) / 2), -1, HOLDER_T + 1) for s in (-1, 1)]
    holder = cut(holder, *slots, *(disc(HOLE_D, -1, HOLE_H, x, y) for x, y in PEGS),
                 *(disc(POCKET_D, HOLDER_FLOOR, PAUSE_HOLDER, x, y) for x, y in MAGNETS))
    # RedWizard's cap, only turned to the source's print orientation.
    cap.apply_transform(trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0]))
    cap.apply_translation([-cap.bounds.mean(0)[0], -cap.bounds.mean(0)[1], -cap.bounds[0][2]])
    return holder, cap


def plug_outline(extra, ribs=0):
    shape = LineString([(-PLUG_HALF, 0), (PLUG_HALF, 0)]).buffer(PLUG_R + extra, 64)
    if ribs:   # three small ribs on each round end, where the rails grip
        for side in (-1, 1):
            for x, y in ((1, 0), (0.64, 0.77), (0.64, -0.77)):
                tip = PLUG_R + extra + ribs - 0.5
                shape = shape.union(Point(side * (PLUG_HALF + tip * x), tip * y).buffer(0.5, 16))
    return shape


def tighter_cap(cap, extra, ribs, dots):
    """The cap with a larger plug, a tapered tip and dots that tell the sizes apart."""
    def ring(shape, z0, z1):
        return prism(shape.difference(plug_outline(-0.8)), z0, z1)

    z0, z1 = PLUG_Z
    parts = [ring(plug_outline(extra, ribs), z0 - 0.4, z1 - LEAD_IN)]
    steps = 5
    for k in range(steps):
        f = 1 - (k + 1) / (steps + 1)
        shape = plug_outline(extra * f, ribs * f if ribs * f > 0.05 else 0)
        parts.append(ring(shape, z1 - LEAD_IN - 0.01, z1 - LEAD_IN * (1 - (k + 1) / steps)))
    return cut(union(cap, *parts), *(disc(2, z1 - 0.6, z1 + 1, 12 + 3.5 * k) for k in range(dots)))


def test_part():
    """Two coupons on one plate: a magnet and a peg, and a magnet and a hole."""
    shape = rounded(14, 26, 2)
    low = union(chamfered(shape, BASE_T), peg(0, 8))
    low = cut(low, disc(POCKET_D, BASE_FLOOR, PAUSE_BASE, 0, -5.5))
    high = cut(chamfered(shape, HOLDER_T), disc(HOLE_D, -1, HOLE_H, 0, 8),
               disc(POCKET_D, HOLDER_FLOOR, PAUSE_HOLDER, 0, -5.5))
    return low, high


if __name__ == "__main__":
    holder, cap = holder_part()
    cap = tighter_cap(cap, CAP_EXTRA, 0, CAP_DOTS)
    low, high = test_part()
    for name, mesh in (("t7-base", base_part()), ("t7-drive-holder", holder), ("t7-cable-cap", cap),
                       ("test-base", low), ("test-holder", high)):
        mesh.export(ROOT / f"{name}.stl")
        m = trimesh.load(ROOT / f"{name}.stl")
        print(name, m.extents.round(2), "closed" if m.is_watertight else "OPEN",
              f"{m.volume/1000:.1f} cm3, {len(m.split(only_watertight=False))} shell(s)")
    print(f"Pause: base {PAUSE_BASE:.1f} mm, holder {PAUSE_HOLDER:.1f} mm")
