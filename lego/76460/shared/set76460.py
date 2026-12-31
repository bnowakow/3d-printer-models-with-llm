"""Shared geometry for the LEGO 76460 accessories: fit dimensions, studs and the assembled set.

Millimeters; x right, y away from the viewer, z up. Each build's origin is on its bottom face.
"""
import math
import numpy as np
from manifold3d import CrossSection as C, JoinType, Manifold as M, OpType
from ldraw import part

# ---- fit dimensions to tune after printing stud-fit-test ----
STUD_D = 4.9          # tighter printed grip, selected from the included fit gauge
STUD_H = 1.7          # above the surface the brick rests on
SOCKET_D = 3.7        # stool legs are 3.2 mm bars
SOCKET_DEPTH = 2.4
RECESS = 0.8          # indent around plate-based builds
CLEAR = 0.4           # indent side clearance


def seg(r): return 32 if r < 6 else 64 if r < 15 else 128
def box(x0, x1, y0, y1, z0, z1): return M.cube([x1-x0, y1-y0, z1-z0]).translate([x0, y0, z0])
def cyl(x, y, z0, z1, r, r2=None): return M.cylinder(z1-z0, r, r if r2 is None else r2, seg(r)).translate([x, y, z0])
def ycyl(x, z, y0, y1, r, r2=None): return M.cylinder(y1-y0, r, r if r2 is None else r2, seg(r)).rotate([-90, 0, 0]).translate([x, y0, z])
def union(parts): return M.batch_boolean(list(parts), OpType.Add)
def rounded(w, d, h, r): return C.square([w-2*r, d-2*r], True).offset(r, JoinType.Round, 2, 48).extrude(h)


def lancet(w, h, depth):
    """Pointed arch standing in x/z, base centered on the origin, extruded along +y."""
    spring = h - w * math.sqrt(3) / 2
    arch = C.circle(w, 128).translate([-w/2, spring]) ^ C.circle(w, 128).translate([w/2, spring])
    c = C.square([w, spring + .01]).translate([-w/2, 0]) + (arch ^ C.square([w, h]).translate([-w/2, spring]))
    return c.extrude(depth).rotate([90, 0, 0]).translate([0, depth, 0])


# ---- how each build meets the print: stud cells that are free in the real underside ----
STUDS = {
    'tower': [(-12, -4), (12, -4), (-12, -12), (12, -12), (-4, -20), (4, -20)],  # 18646 half-round plate
    'hourglass': [(x, y) for x in (-20, -4, 4, 20) for y in (-4, 4)],            # 3795 plate 2 x 6
    'table': [(x, y) for x in (-20, 20) for y in (-12, 12)],                     # two 3710 plates 1 x 4
    'figure': [(-4, 0), (4, 0)],                                                 # 41879 short legs
    'mcgonagall': [(x, y) for x in (-4, 4) for y in (0, 8)],                     # 36036 skirt
    'cat': [(0, 0), (0, 8)],                                                     # 13786, paws straddle studs
}
STOOL_LEGS = [(x, y) for x in (-4, 4) for y in (-4, 4)]


def stud(x, y, d=STUD_D):
    return cyl(x, y, -.5, STUD_H-.3, d/2) + cyl(x, y, STUD_H-.3, STUD_H, d/2, d/2-.3)


def footprint(kind):
    c = CLEAR
    if kind == 'tower':
        half = C.circle(24+c, 128) ^ C.square([60, 60]).translate([-30, -60])
        return half + C.square([48+2*c, c+.01]).translate([-24-c, -.01])
    w, d = {'hourglass': (48, 16), 'table': (48, 32)}[kind]
    return C.square([w+2*c, d+2*c], True)


def seat(kind, x, y, z, rz=0):
    """(cut, add, z of the brick's bottom) for one build on a surface at height z."""
    at = lambda m, h: m.rotate([0, 0, rz]).translate([x, y, h])
    if kind == 'stool':
        holes = union(cyl(a, b, -SOCKET_DEPTH, .01, SOCKET_D/2) + cyl(a, b, -.4, .01, SOCKET_D/2, SOCKET_D/2+.4) for a, b in STOOL_LEGS)
        return at(holes, z), M(), z-SOCKET_DEPTH
    studs = union(stud(a, b) for a, b in STUDS[kind])
    if kind in ('tower', 'hourglass', 'table'):
        return at(footprint(kind).extrude(30), z-RECESS), at(studs, z-RECESS), z-RECESS
    return M(), at(studs, z), z


# ---- the assembled set from LDraw parts ----
TAN, BROWN, DARK, GOLD, BLACK = '#dcc68c', '#5a2d18', '#3a1f12', '#c8963c', '#2a2a2e'
RED, GREEN, BLUE, YELLOW, NOUGAT = '#c4281c', '#1f8a45', '#1f6fc0', '#f0b81c', '#a9683c'
GREY, SKIN, CYAN, CLEARP, ORANGE = '#9a9da0', '#eebd96', '#7fdde0', '#e4ecef', '#8f4523'
HOUSES = [GREEN, BLUE, RED, YELLOW]


def rot(rx=0, ry=0, rz=0):
    a, b, c = map(math.radians, (rx, ry, rz))
    X = np.array([[1, 0, 0], [0, math.cos(a), -math.sin(a)], [0, math.sin(a), math.cos(a)]])
    Y = np.array([[math.cos(b), 0, math.sin(b)], [0, 1, 0], [-math.sin(b), 0, math.cos(b)]])
    Z = np.array([[math.cos(c), -math.sin(c), 0], [math.sin(c), math.cos(c), 0], [0, 0, 1]])
    return Z @ Y @ X


def P(name, color, x, y, z, rx=0, ry=0, rz=0): return part(name) @ rot(rx, ry, rz).T + (x, y, z), color
def move(parts, x=0, y=0, z=0, rx=0, ry=0, rz=0): return [(t @ rot(rx, ry, rz).T + (x, y, z), c) for t, c in parts]


def tower(spin=20):
    out = [P('18646', BROWN, 0, 0, 3.2), P('26601', TAN, 16, -8, 6.4), P('26601', TAN, -16, -8, 6.4, rz=-90),
           P('86876', TAN, 0, -12, 12.8), P('3023b', TAN, 0, -12, 16), P('30136', TAN, 0, -12, 25.6), P('3003', TAN, 0, -8, 35.2),
           P('3700', BLACK, 0, -12, 44.8), P('3700', BLACK, 0, -4, 44.8), P('3003', TAN, 0, -8, 54.4),
           P('30987', TAN, 8, 0, 54.4), P('30987', TAN, -8, 0, 54.4, rz=-90), P('18980', TAN, 0, -8, 57.6),
           P('3023b', TAN, 0, -4, 60.8), P('3710', NOUGAT, 0, -12, 60.8), P('50950', TAN, 12, -4, 67.2, rz=90),
           P('50950', TAN, -12, -4, 67.2, rz=-90), P('3023b', TAN, 0, -12, 64), P('93273', TAN, 0, -12, 60.8, rz=90),
           P('25269', BLACK, 0, -19.2, 8.4, rx=90)]
    wheel = [P('11213', BLACK, 0, 0, 0), P('92947', BLACK, 0, 0, 9.6), P('14769', BLACK, 0, 0, 12.8)]
    for i, c in enumerate(HOUSES):
        wheel += move([P('3068b', c, 0, 16, 3.2), P('25269', c, 12, 12, 3.2, rz=-90)], rz=90*i)
    return out + move(move(wheel, rz=spin), 0, -19.2, 40.8, rx=90)


def hourglass():
    out = [P('3795', BROWN, 0, 0, 3.2)] + [P('15573', GOLD, x, 0, 6.4, rz=90) for x in range(-20, 21, 8)]
    out += [P('20482', GOLD, 20, 0, 9.6)] + [P('37762', GOLD, 20, 0, 9.6+12.8*i) for i in range(3)]
    out += [P('85861', GOLD, -20, 0, 9.6), P('37762', GOLD, -20, 0, 9.6), P('37762', GOLD, -20, 0, 32)]
    out += [P('4697b', GOLD, -20, 0, 26, rz=90), P('35459', DARK, -28, 0, 26, ry=-90)]
    out += [P('30663', BLACK, -31.2, 0, 26+d, ry=-90) for d in (-8, 8)]
    for x, c in zip((-12, -4, 4, 12), HOUSES):
        out += [P('3062b', c, x, 0, 16), P('95228', CLEARP, x, 0, 35.2), P('3062b', c, x, 0, 44.8), P('20482', GOLD, x, 0, 48)]
    out += [P('77850', '#8a7a60', x, 0, 51.2) for x in (-12, 12)] + [P('87580', GOLD, x, 0, 54.4) for x in (-16, 0, 16)]
    return out + [P('3068b', BROWN, x, 0, 57.6) for x in (-16, 0, 16)]


def table():
    out = [P('3710', BROWN, x, 0, 3.2, rz=90) for x in (-20, 20)] + [P('6636', BROWN, 0, y, 6.4) for y in (-12, 12)]
    out += [P('30136', ORANGE, x, 0, 12.8, rz=90) for x in (-20, 20)] + [P('3795', BROWN, 0, 0, 16)]
    out += [P('18674', GREY, -8, 0, 19.2), P('4032a', GREY, 8, 0, 19.2), P('42876', ORANGE, -8, 0, 20, rz=60)]
    out += [P('85861', RED, 12, 4, 22.4), P('85861', GREEN, 4, -4, 22.4)]
    return out + [P('2343', GOLD, x, y, 32) for x, y in ((-20, -4), (20, 4))]


def stool():
    out = [P('67095', BROWN, 0, 0, 16)]
    for x, y in STOOL_LEGS:
        out += [P('85861', BROWN, x, y, 9.6, rx=180), P('78258', BROWN, x, y, 8)]
    return out


def figure(who):
    robe, leg = ('#1d5a38', 16) if who == 'mcgonagall' else ('#2b2b30', 9.6)
    t, h = leg + 12.8, leg + 22.4
    out = [P('36036' if leg == 16 else '41879a', robe, 0, 0, leg), P('973', robe, 0, 0, t), P('3626b', SKIN, 0, 0, h)]
    for s, arm in ((-1, '3818'), (1, '3819')):
        out += [P(arm, robe, 6.2*s, 0, t-3.6, ry=-10*s), P('3820', SKIN, 9.4*s, -4, t-10.8, rx=45, ry=0)]
    top, color = {'mcgonagall': ('6131', BLACK), 'harry': ('17349', '#63381f'), 'draco': ('98726', '#ecd57a'),
                  'hermione': ('95225', '#7a3e1d')}[who]
    return out + [P(top, color, 0, 0, h)]


def cat(): return [P('13786', CYAN, 0, 0, 0)]


BUILDS = {'tower': tower, 'hourglass': hourglass, 'table': table, 'stool': stool, 'cat': cat}


def build(name): return BUILDS[name]() if name in BUILDS else figure(name)
def seat_kind(name): return 'figure' if name in ('harry', 'draco', 'hermione') else name


class Assembly:
    """Places builds, cuts and adds their seats, and checks the result."""
    def __init__(self): self.items = []

    def put(self, solid, name, x, y, z, rz=0):
        cut, add, low = seat(seat_kind(name), x, y, z, rz)
        self.items.append((name, move(build(name), x, y, low, rz=rz), add))
        return solid - cut + add

    def loose(self, name, parts): self.items.append((name, parts, M()))
    def lego(self): return [p for _, parts, _ in self.items for p in parts]

    def check(self, printed):
        """No part hull may enter the print (seat studs aside) or another build."""
        check_studs()
        hulls = []
        for name, parts, studs in self.items:
            solid = union(M.hull_points(t.reshape(-1, 3)) for t, _ in parts)
            hit = ((solid ^ printed) - studs).volume()
            assert hit < 1.5, f'{name} overlaps the print by {hit:.1f} mm3'
            for other, h in hulls:
                assert (solid ^ h).volume() < .5, f'{name} touches {other}: {(solid ^ h).volume():.1f} mm3'
            hulls.append((name, solid))
        print('  fit check passed:', ', '.join(n for n, _ in hulls))
        return hulls


def check_studs():
    """Each stud must clear, by no more than nominal contact, the walls and tubes of the real underside."""
    under = {'tower': [P('18646', '', 0, 0, 3.2)], 'hourglass': [P('3795', '', 0, 0, 3.2)],
             'table': [P('3710', '', x, 0, 3.2, rz=90) for x in (-20, 20)], 'figure': [P('41879a', '', 0, 0, 9.6)],
             'mcgonagall': [P('36036', '', 0, 0, 16)], 'cat': cat()}
    w = np.random.default_rng(0).dirichlet([1, 1, 1], 400)
    for kind, parts in under.items():
        t = np.concatenate([p for p, _ in parts])
        t = t[(t[..., 2].min(1) < 1.4)]
        pts = np.concatenate([np.einsum('ij,njk->nik', w, t).reshape(-1, 3), t.reshape(-1, 3)])
        pts = pts[pts[:, 2] < 1.4]
        gap = [np.hypot(pts[:, 0]-x, pts[:, 1]-y).min() - STUD_D/2 for x, y in STUDS[kind]]
        print(f'  {kind}: nominal stud to wall gap {min(gap):+.2f} to {max(gap):+.2f} mm')
        assert min(gap) > -.12, kind


def write_stl(path, solid):
    import struct
    g = solid.to_mesh()
    v, f = np.asarray(g.vert_properties, '<f4')[:, :3], np.asarray(g.tri_verts)
    t = v[f]
    n = np.cross(t[:, 1]-t[:, 0], t[:, 2]-t[:, 0])
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-12)[:, None]
    rec = np.zeros(len(t), [('n', '<3f4'), ('t', '<9f4'), ('a', '<u2')])
    rec['n'], rec['t'] = n, t.reshape(-1, 9)
    path.write_bytes(path.stem.encode()[:80].ljust(80, b'\0') + struct.pack('<I', len(t)) + rec.tobytes())
    b = solid.bounding_box()
    pieces = len(solid.decompose())
    print(f'{path.name}: {b[3]-b[0]:.1f} x {b[4]-b[1]:.1f} x {b[5]-b[2]:.1f} mm, {pieces} solid, {solid.volume()/1000:.0f} cm3')
    assert pieces == 1 and abs(b[2]) < 1e-4
