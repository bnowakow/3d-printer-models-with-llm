#!/usr/bin/env python3
"""Build the two-part Lexar E300 holder: a taped base and a drive holder, joined by magnets.

A fork of ../samsung-t7-macbook-holder, which it uses for its shared shapes,
magnets, strips and pegs. See LICENSE.md.
Needs: pip install numpy scipy trimesh manifold3d shapely networkx mapbox_earcut
Output: e300-base.stl, e300-drive-holder.stl, e300-cable-cap.stl and
test-fit.stl: a short piece of the holder, to try the drive and the cap.
Coordinates: X = 38 mm side of the drive, Y = 115 mm side (open end at -Y).
Z = 0 is the print bed: the lid side of the base, and the base side of the holder.
"""
from pathlib import Path
import importlib.util
import math

import trimesh
from shapely.geometry import LineString, box as rect

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("t7", ROOT.parent / "samsung-t7-macbook-holder/make-holder.py")
t7 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(t7)

# Lexar's stated size, in millimetres. The long sides are fully rounded.
DRIVE_W, DRIVE_L, DRIVE_H = 38.0, 115.0, 12.0

# Room around the drive. Width and height as in the T7 holder.
PLAY = 0.8
PLAY_L = 1.0

# Cable cap: the flange stays outside, the plug grips between the rails.
FLANGE_T, PLUG_L = 2.6, 4.6
CAP_EXTRA = 0.15         # plug beyond the pocket on every side, as chosen for the T7
OPENING = (26.0, 8.0)    # shows the light, and leaves room for the port to be off-centre

SIDE = 2.4               # side and end walls
R = (DRIVE_H + PLAY) / 2                       # radius of the pocket's rounded sides
FLAT = (DRIVE_W + PLAY) / 2 - R                # half the flat part of the pocket
OUTER_R = R + SIDE
OUTER = FLAT + OUTER_R                         # half the outer width
POCKET_L = DRIVE_L + PLAY_L + PLUG_L
HALF_LENGTH = (POCKET_L + SIDE) / 2            # half the outer length, without the cap
END_INNER = HALF_LENGTH - SIDE                 # inside face of the closed end wall
CENTRE = t7.HOLDER_T + R                       # height of the drive's middle in the holder

MAGNETS = [(x, y) for x in (t7.REACH - OUTER, OUTER - t7.REACH)
           for y in (t7.REACH - HALF_LENGTH, HALF_LENGTH - t7.REACH)]
PEGS = [(x, y) for x in (-17.2, 17.2) for y in (-35, 35)]
SLOT_X, SLOT_Y = (4.0, 12.0), 45               # cooling slots
CROSS_Y = 8.8            # centre of each crosswise strip, either side of the middle
TEST_L = 15.0            # length of the fit test


def stadium(r, z=0):
    return LineString([(-FLAT, z), (FLAT, z)]).buffer(r, 64)


def strips(margin=0.0, end=0.0):
    """Outlines of the four strips, tabs included: one lengthwise at each short end, two crosswise."""
    w, stuck = t7.STRIP_W / 2 + margin, t7.STRIP_L - t7.STRIP_TAB + end
    tab = t7.STRIP_TAB
    return [rect(-w, HALF_LENGTH - stuck, w, HALF_LENGTH + tab),
            rect(-w, -HALF_LENGTH - tab, w, stuck - HALF_LENGTH),
            rect(OUTER - stuck, CROSS_Y - w, OUTER + tab, CROSS_Y + w),
            rect(-OUTER - tab, -CROSS_Y - w, stuck - OUTER, w - CROSS_Y)]


def base_part():
    plate = t7.chamfered(t7.rounded(2 * OUTER, 2 * HALF_LENGTH, 2), t7.BASE_T)
    plate = t7.union(plate, *(t7.peg(*p) for p in PEGS))
    # Insets run out through the edges, so the pull tabs stay reachable.
    insets = [t7.prism(s, -1, t7.INSET_H) for s in strips(margin=0.3, end=1)]
    return t7.cut(plate, *insets, *(t7.disc(t7.POCKET_D, t7.BASE_FLOOR, t7.PAUSE_BASE, *p) for p in MAGNETS))


def shell(y0, y1, inner):
    """Flat floor and rails that wrap over the drive's rounded sides, open at y0."""
    body = t7.union(t7.chamfered(rect(-OUTER, y0, OUTER, y1), CENTRE),
                    t7.along_y(stadium(OUTER_R, CENTRE), y0, y1))
    lip = FLAT + R * math.cos(math.radians(t7.LIP_ANGLE))
    return t7.cut(body, t7.along_y(stadium(R, CENTRE), y0 - 1, inner),
                  t7.along_y(rect(-lip, CENTRE, lip, 60), y0 - 1, inner))


def holder_part():
    slots = [t7.prism(t7.rounded(SLOT_X[1] - SLOT_X[0], 2 * SLOT_Y, 1.5, s * sum(SLOT_X) / 2), -1, t7.HOLDER_T + 1)
             for s in (-1, 1)]
    return t7.cut(shell(-HALF_LENGTH, HALF_LENGTH, END_INNER), *slots,
                  *(t7.disc(t7.HOLE_D, -1, t7.HOLE_H, *p) for p in PEGS),
                  *(t7.disc(t7.POCKET_D, t7.HOLDER_FLOOR, t7.PAUSE_HOLDER, *p) for p in MAGNETS))


def cap_part():
    """Cap standing on its flange. The plug tapers by CAP_EXTRA and a little more at its tip."""
    top = FLANGE_T + PLUG_L
    plug = trimesh.util.concatenate([
        t7.prism(stadium(R + CAP_EXTRA), FLANGE_T - 0.4, top - t7.LEAD_IN),
        t7.prism(stadium(R - 0.1), top - 0.01, top)]).convex_hull
    return t7.cut(t7.union(t7.prism(stadium(OUTER_R), 0, FLANGE_T), plug),
                  t7.prism(t7.rounded(*OPENING, 1.5), -1, top + 1))


def test_part():
    return shell(-TEST_L / 2, TEST_L / 2, TEST_L)


if __name__ == "__main__":
    for name, mesh in (("e300-base", base_part()), ("e300-drive-holder", holder_part()),
                       ("e300-cable-cap", cap_part()), ("test-fit", test_part())):
        mesh.export(ROOT / f"{name}.stl")
        m = trimesh.load(ROOT / f"{name}.stl")
        print(name, m.extents.round(2), "closed" if m.is_watertight else "OPEN",
              f"{m.volume/1000:.1f} cm3, {len(m.split(only_watertight=False))} shell(s)")
    print(f"Pause: base {t7.PAUSE_BASE:.1f} mm, holder {t7.PAUSE_HOLDER:.1f} mm")
