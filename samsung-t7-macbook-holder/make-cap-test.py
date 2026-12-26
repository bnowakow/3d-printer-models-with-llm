#!/usr/bin/env python3
"""Build tighter versions of the cable cap, to find the one that fits a printed holder.

Run make-holder.py first. Output: cap-fit-1.stl to cap-fit-4.stl, and one Bambu Studio
project with all four. Dots on the end of the plug, which faces the drive, give the number.
"""
import importlib.util
from pathlib import Path

import trimesh
from shapely.geometry import LineString, Point

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pack", ROOT / "make-3mf.py")
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)
holder = pack.holder

# Number: extra plug size on every side (mm), and height of the crush ribs on top of that.
CAPS = {1: (0.15, 0), 2: (0.30, 0), 3: (0.45, 0), 4: (0.15, 0.40)}
PLUG_Z = (2.6, 7.2)      # the plug, above the flange
LEAD_IN = 1.4            # the plug tapers to its original size over this length
HALF, R = 24.5, 4.4      # original plug: 57.8 x 8.8 mm with round ends


def outline(extra, ribs=0):
    shape = LineString([(-HALF, 0), (HALF, 0)]).buffer(R + extra, 64)
    if ribs:   # three small ribs on each round end, where the rails grip
        for side in (-1, 1):
            for x, y in ((1, 0), (0.64, 0.77), (0.64, -0.77)):
                tip = R + extra + ribs - 0.5
                shape = shape.union(Point(side * (HALF + tip * x), tip * y).buffer(0.5, 16))
    return shape


def ring(shape, z0, z1):
    return holder.prism(shape.difference(outline(-0.8)), z0, z1)


def cap(extra, ribs, number):
    mesh = trimesh.load(ROOT / "t7-cable-cap.stl")
    z0, z1 = PLUG_Z
    parts = [ring(outline(extra, ribs), z0 - 0.4, z1 - LEAD_IN)]
    steps = 5
    for k in range(steps):
        f = 1 - (k + 1) / (steps + 1)
        shape = outline(extra * f, ribs * f if ribs * f > 0.05 else 0)
        parts.append(ring(shape, z1 - LEAD_IN - 0.01, z1 - LEAD_IN * (1 - (k + 1) / steps)))
    mesh = holder.union(mesh, *parts)
    dots = [holder.disc(2, z1 - 0.6, z1 + 1, 12 + 3.5 * k) for k in range(number)]
    return holder.cut(mesh, *dots)


if __name__ == "__main__":
    for n, (extra, ribs) in CAPS.items():
        cap(extra, ribs, n).export(ROOT / f"cap-fit-{n}.stl")
        m = trimesh.load(ROOT / f"cap-fit-{n}.stl")
        s = m.section(plane_origin=[0, 0, 4], plane_normal=[0, 0, 1]).bounds
        print(n, "closed" if m.is_watertight else "OPEN", len(m.split(only_watertight=False)),
              "plug", (s[1] - s[0])[:2].round(2), "all", m.extents.round(2))
    pack.PROJECT = "t7-cap-fit-test-A1-mini.3mf"
    pack.PLATES = [("Cable cap fit test, 1 to 4 dots", False,
                    [(f"cap-fit-{n}.stl", (90, 36 + 27 * n - 13.5)) for n in CAPS])]
    pack.pack(enable_support="0")   # the caps need none
