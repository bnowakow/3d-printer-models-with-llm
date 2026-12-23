"""Two single-piece wall shelves for LEGO 10281. Units: mm.

Fit dimensions are estimates until checked against an assembled set. The
front of the LEGO model faces away from the wall (positive Y).
"""
import importlib.util
from pathlib import Path

ROOT = Path(__file__).parent
HELPER = ROOT.parent / '11380' / 'make-stand.py'
spec = importlib.util.spec_from_file_location('mesh_helper', HELPER)
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)

VARIANTS = {
    # Inner dimensions between the low retaining lips. Measure these on the
    # actual model; the official 20 x 21 cm figure includes the foliage.
    'pot-only': dict(inner_width=134, inner_depth=104, outer_width=150,
                     outer_depth=121, label='Black pot, brown stand removed'),
    'complete-set': dict(inner_width=160, inner_depth=132, outer_width=176,
                         outer_depth=149, label='Black pot on brown LEGO stand'),
}
WALL_THICKNESS = 10
BASE_TOP = 56
BASE_THICKNESS = 8
LIP_HEIGHT = 5
BACK_HEIGHT = 92
HOLE_RADIUS = 2.7  # 5.4 mm pass-through for M5 wall screws


def build(variant):
    p = VARIANTS[variant]
    width, depth = p['outer_width'], p['outer_depth']
    cells = set()
    # Broad wall flange, full flat shelf, low front/side stops. Four M5 holes
    # sit above and below the shelf and remain reachable with the set removed.
    for x in range(width):
        for y in range(depth):
            for z in range(BACK_HEIGHT):
                flange = y < WALL_THICKNESS and z < BACK_HEIGHT
                deck = BASE_TOP - BASE_THICKNESS <= z < BASE_TOP
                lip = (BASE_TOP <= z < BASE_TOP + LIP_HEIGHT and
                       (x < 8 or x >= width - 8 or y >= depth - 7))
                # Two deep vertical gussets run from the outer deck edge back
                # to the lower wall flange, with a solid root into both.
                gusset = (z < BASE_TOP - BASE_THICKNESS and
                           (14 <= x < 24 or width - 24 <= x < width - 14) and
                           y < depth - 8 and
                           z >= max(0, int((BASE_TOP - BASE_THICKNESS) *
                                          (y - WALL_THICKNESS) / (depth - WALL_THICKNESS - 8))))
                if flange or deck or lip or gusset:
                    cells.add((x, y, z))
    # Screw axis points into wall. Voxel center sampling retains a clean
    # round hole in the printed flange, no reliance on self-tapping plastic.
    for cx in (18, width - 18):
        for cz in (17, 77):
            for x in range(cx - 3, cx + 4):
                for z in range(cz - 3, cz + 4):
                    if (x + .5 - cx)**2 + (z + .5 - cz)**2 < HOLE_RADIUS**2:
                        for y in range(WALL_THICKNESS):
                            cells.discard((x, y, z))
    return helper.mesh(cells)


if __name__ == '__main__':
    for variant in VARIANTS:
        name = f'10281-wall-shelf-{variant}'
        vertices, triangles = build(variant)
        helper.stl(ROOT / f'{name}.stl', vertices, triangles)
        helper.project(ROOT / f'{name}.3mf', name, vertices, triangles)
        print(name, len(vertices), 'vertices', len(triangles), 'triangles')
