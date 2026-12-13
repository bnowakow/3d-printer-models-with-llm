"""Generate the side-down hook STLs and a dimensionally accurate profile preview."""

from collections import Counter
from math import dist, hypot
from pathlib import Path
from struct import pack

SIZES = {
    # name: (mounting width, height, projection, rise above the seat)
    "mini": (17, 24, 21, 10),
    "small": (20, 37, 25, 11),
    "medium": (23, 58, 29, 13),
    "large": (23, 79, 31, 14),
}
HERE = Path(__file__).resolve().parent


def profile(height, depth, rise):
    """Counter-clockwise outline in wall distance / mounted height."""
    points = [(0, 0)]

    def line(x, y):
        points.append((x, y))

    def curve(c1, c2, end):
        start = points[-1]
        for step in range(1, 13):
            t = step / 12
            u = 1 - t
            points.append(tuple(
                u**3 * a + 3 * u**2 * t * b + 3 * u * t**2 * c + t**3 * d
                for a, b, c, d in zip(start, c1, c2, end)
            ))

    # A continuous root blends into a shallow seat. The two sides of
    # the tapered lip meet in a smooth cap about 5 mm across.
    line(4, 0)
    curve((7, 0), (7, 4), (12, 4))
    curve((depth - 8, 4), (depth, 8), (depth, 15 + rise - 4))
    curve((depth, 15 + rise - 0.5), (depth - 0.8, 15 + rise), (depth - 2.2, 15 + rise))
    curve((depth - 4.2, 15 + rise), (depth - 4.7, 15 + rise - 1.8), (depth - 5, 15 + rise - 4))
    curve((depth - 6, 16), (depth - 9, 15), (depth - 12, 15))
    curve((depth - 15, 15), (5, 16), (5, 21))
    line(5, height - 1)
    curve((5, height - 0.4), (4.6, height), (4, height))
    line(0, height)
    return points


def cross(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def triangulate(points):
    remaining = list(range(len(points)))
    while len(remaining) > 3:
        for index, b in enumerate(remaining):
            a = remaining[index - 1]
            c = remaining[(index + 1) % len(remaining)]
            triangle = (points[a], points[b], points[c])
            edges = list(zip(triangle, triangle[1:] + triangle[:1]))
            if cross(*triangle) <= 1e-8:
                continue
            if any(
                all(cross(start, end, points[p]) >= -1e-8 for start, end in edges)
                for p in remaining if p not in (a, b, c)
            ):
                continue
            yield a, b, c
            remaining.pop(index)
            break
        else:
            raise ValueError("Could not triangulate hook outline")
    yield tuple(remaining)


def inset(points, amount):
    """Offset inward along the adjacent edge normals to bevel the sides."""
    result = []
    for i, point in enumerate(points):
        normals = []
        for a, b in ((points[i-1], point), (point, points[(i+1) % len(points)])):
            length = dist(a, b)
            normals.append(((a[1] - b[1]) / length, (b[0] - a[0]) / length))
        (ax, ay), (bx, by) = normals
        scale = amount / (1 + ax * bx + ay * by)
        result.append((point[0] + scale * (ax + bx), point[1] + scale * (ay + by)))
    return result


def mesh(points, width):
    bevel = 0.6
    inside = inset(points, bevel)
    count = len(points)
    layers = [(inside, 0), (points, bevel), (points, width - bevel), (inside, width)]
    vertices = [(x, y, z) for ring, z in layers for x, y in ring]
    triangles = []
    for a, b, c in triangulate(inside):
        triangles.extend([(c, b, a), (a + 3 * count, b + 3 * count, c + 3 * count)])
    for layer in range(3):
        for i in range(count):
            a = layer * count + i
            b = layer * count + (i + 1) % count
            triangles.extend([(a, b, b + count), (a, b + count, a + count)])

    directed_edges = Counter(
        (a, b) for face in triangles for a, b in zip(face, face[1:] + face[:1])
    )
    assert all(n == directed_edges[b, a] == 1 for (a, b), n in directed_edges.items())
    return vertices, triangles


def write_stl(name, vertices, triangles):
    with (HERE / f"command-hook-{name}.stl").open("wb") as output:
        output.write(b"Command clothes hook, millimetres".ljust(80, b"\0"))
        output.write(pack("<I", len(triangles)))
        for face in triangles:
            a, b, c = (vertices[i] for i in face)
            u = [q - p for p, q in zip(a, b)]
            v = [q - p for p, q in zip(a, c)]
            normal = [u[i-2] * v[i-1] - u[i-1] * v[i-2] for i in range(3)]
            length = hypot(*normal)
            assert length > 1e-8
            output.write(pack("<12fH", *(p / length for p in normal), *a, *b, *c, 0))


def main():
    preview = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 350">',
        '<rect width="540" height="350" fill="#f5f7f9"/>',
        '<text x="24" y="35" font-family="sans-serif" font-size="19" fill="#203246">'
        'Haczyki Command – widok z boku</text>',
    ]
    for i, (name, (width, height, depth, rise)) in enumerate(SIZES.items()):
        points = profile(height, depth, rise)
        write_stl(name, *mesh(points, width))
        x = 30 + 130 * i
        coords = " ".join(f"{x + 3*p:.2f},{295 - 3*q:.2f}" for p, q in points)
        preview.extend([
            f'<path d="M{x-4} {295-3*height}V298" stroke="#94a3b8" stroke-width="2"/>',
            f'<polygon points="{coords}" fill="#16746f" stroke="#0c4c49"/>',
            f'<text x="{x}" y="316" font-family="sans-serif" font-size="14" fill="#203246">'
            f'{name.title()}</text>',
            f'<text x="{x}" y="335" font-family="sans-serif" font-size="11" fill="#405567">'
            f'{width} × {height} mm · zasięg {depth}</text>',
        ])
    preview.append("</svg>")
    (HERE / "profile-preview.svg").write_text("\n".join(preview) + "\n")


if __name__ == "__main__":
    main()
