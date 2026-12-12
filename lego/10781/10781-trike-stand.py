"""Generate the LEGO 10781 trike stand as a binary STL in millimeters."""

from collections import Counter
from itertools import pairwise
from math import sqrt
from pathlib import Path
from struct import pack

# LEGO 6403109 instruction booklet, pp. 22–35.
# Nominal 64 mm wheelbase from the shared 70682 frame's stud pitch.
# Rear tire centers are estimated at 23 mm from the model centerline:
# 16 mm nominal half-frame width plus half a 14 mm tire.
WHEELBASE = 64
REAR_HALF_TRACK = 23
TIRE_WIDTH = 14
FRONT_DIAMETER = 24
REAR_DIAMETER = 30.4
FRONT_SIDE_PLAY = 2
REAR_SIDE_PLAY = 3
FORE_AFT_PLAY = 2

FLOOR = 3
TOP = 7
FLAT_HALF_LENGTH = 7
END_RAMP = 9
SIDE_RAMP = 4
BASE_MARGIN = 6

# The tire diameters are catalog values for parts 89201 and 92402.
WHEELS = (
    (WHEELBASE, 0, FRONT_DIAMETER, FRONT_SIDE_PLAY),
    (0, -REAR_HALF_TRACK, REAR_DIAMETER, REAR_SIDE_PLAY),
    (0, REAR_HALF_TRACK, REAR_DIAMETER, REAR_SIDE_PLAY),
)


def pocket_height(x, y, wheel):
    cx, cy, _, side_play = wheel
    longitudinal = (abs(x - cx) - FLAT_HALF_LENGTH) / END_RAMP
    transverse = (abs(y - cy) - TIRE_WIDTH / 2 - side_play) / SIDE_RAMP
    fraction = min(1, max(0, longitudinal, transverse))
    return FLOOR + (TOP - FLOOR) * fraction


def height(x, y):
    return min(pocket_height(x, y, wheel) for wheel in WHEELS)


def grid_axis(low, high, intervals):
    points = {low, high}
    for start, end in intervals:
        steps = max(1, round((end - start) * 2))
        points.update(start + (end - start) * step / steps for step in range(steps + 1))
    return sorted(points)


def mesh():
    half_length = FLAT_HALF_LENGTH + END_RAMP
    half_width = TIRE_WIDTH / 2 + REAR_SIDE_PLAY + SIDE_RAMP
    x_intervals = [(cx - half_length, cx + half_length) for cx in (0, WHEELBASE)]
    y_intervals = [(cy - half_width, cy + half_width) for _, cy, _, _ in WHEELS]
    xs = grid_axis(-half_length - BASE_MARGIN, WHEELBASE + half_length + BASE_MARGIN, x_intervals)
    edge_y = REAR_HALF_TRACK + half_width + BASE_MARGIN
    ys = grid_axis(-edge_y, edge_y, y_intervals)
    triangles = []

    def quad(a, b, c, d):
        triangles.extend(((a, b, c), (a, c, d)))

    for x0, x1 in pairwise(xs):
        for y0, y1 in pairwise(ys):
            xy = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
            quad(*[(x, y, height(x, y)) for x, y in xy])
            quad(*[(x, y, 0) for x, y in reversed(xy)])

    perimeter = (
        [(x, ys[0]) for x in xs[:-1]]
        + [(xs[-1], y) for y in ys[:-1]]
        + [(x, ys[-1]) for x in xs[:0:-1]]
        + [(xs[0], y) for y in ys[:0:-1]]
    )
    for a, b in pairwise(perimeter + perimeter[:1]):
        quad((*a, 0), (*b, 0), (*b, TOP), (*a, TOP))

    return triangles, xs, ys


def verify_fit(xs, ys):
    # Bound the printed surface over each rectangle by its highest corner.
    # Bound a seated tire over the same rectangle by its lowest possible point.
    for cx, cy, diameter, side_play in WHEELS:
        radius = diameter / 2
        for x0, x1 in pairwise(xs):
            dx = max(0, x0 - cx - FORE_AFT_PLAY, cx - FORE_AFT_PLAY - x1)
            if dx > radius:
                continue
            tire_bottom = FLOOR + radius - sqrt(radius**2 - dx**2)
            for y0, y1 in pairwise(ys):
                if y0 >= cy + TIRE_WIDTH / 2 + side_play or y1 <= cy - TIRE_WIDTH / 2 - side_play:
                    continue
                if max(height(x, y) for x in (x0, x1) for y in (y0, y1)) > tire_bottom + 1e-8:
                    raise ValueError("Tire clearance check failed")


def write_stl(path, triangles):
    edges = Counter()
    volume = 0
    with path.open("wb") as output:
        output.write(b"LEGO 10781 Techno Trike stand".ljust(80, b"\0"))
        output.write(pack("<I", len(triangles)))
        for a, b, c in triangles:
            u = [end - start for start, end in zip(a, b)]
            v = [end - start for start, end in zip(a, c)]
            normal = tuple(u[i - 2] * v[i - 1] - u[i - 1] * v[i - 2] for i in range(3))
            length = sqrt(sum(n*n for n in normal))
            unit = tuple(n / length for n in normal)
            volume += sum(coord * n for coord, n in zip(a, normal)) / 6
            output.write(pack("<12fH", *unit, *a, *b, *c, 0))
            edges.update(((a, b), (b, c), (c, a)))

    assert volume > 0
    assert all(count == 1 and edges[b, a] == 1 for (a, b), count in edges.items())


if __name__ == "__main__":
    triangles, xs, ys = mesh()
    verify_fit(xs, ys)
    write_stl(Path(__file__).with_suffix(".stl"), triangles)
    print(f"{xs[-1] - xs[0]} × {ys[-1] - ys[0]} × {TOP} mm, {len(triangles)} triangles")
