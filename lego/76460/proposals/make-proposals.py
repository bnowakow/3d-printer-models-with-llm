"""Concept geometry for LEGO 76460 accessories: four proposals, checked and rendered.

Needs numpy, manifold3d and Google Chrome. Millimeters; x right, y away from the viewer, z up.
Run: python3 make-proposals.py   ->  proposal-*.png
These are proposals, not print files. Fit dimensions come from stud pitch and photos.
"""
import base64, json, math, subprocess, sys, tempfile, urllib.request
from pathlib import Path
import numpy as np
from manifold3d import CrossSection as C, JoinType, Manifold as M, OpType
HERE = Path(__file__).resolve().parent

TAN, BROWN, DARK, GOLD, BLACK = '#dcc68c', '#5a2d18', '#3a1f12', '#c8963c', '#26262a'
RED, GREEN, BLUE, YELLOW = '#c4281c', '#1f8a45', '#1f6fc0', '#f0b81c'
GREY, SKIN, CYAN = '#9a9da0', '#eebd96', '#7fdde0'
HOUSES = [GREEN, BLUE, RED, YELLOW]
CLEAR = 0.5  # side clearance around every LEGO footprint


def seg(r): return 24 if r < 6 else 48 if r < 15 else 128
def ball(r): return M.sphere(r, 24)


def box(x0, x1, y0, y1, z0, z1):
    return M.cube([x1 - x0, y1 - y0, z1 - z0]).translate([x0, y0, z0])


def cyl(x, y, z0, z1, r, r2=None):
    return M.cylinder(z1 - z0, r, r if r2 is None else r2, seg(r)).translate([x, y, z0])


def ycyl(x, z, y0, y1, r):  # cylinder along y
    return M.cylinder(y1 - y0, r, r, seg(r)).rotate([-90, 0, 0]).translate([x, y0, z])


def union(parts):
    return M.batch_boolean(list(parts), OpType.Add)


def rounded(w, d, h, r):
    return C.square([w - 2*r, d - 2*r], True).offset(r, JoinType.Round).extrude(h)


def lancet(w, h, depth):
    """Pointed gothic arch, standing in x/z, base centered on the origin, extruded along +y."""
    spring = h - w * math.sqrt(3) / 2
    c = C.square([w, spring]).translate([-w/2, 0])
    arch = C.circle(w, 64).translate([-w/2, spring]) ^ C.circle(w, 64).translate([w/2, spring])
    c = c + (arch ^ C.square([w, h]).translate([-w/2, spring - .01]))
    return c.extrude(depth).rotate([90, 0, 0]).translate([0, depth, 0])


# ---------- the LEGO set: nominal envelopes, front faces -y ----------
def tower():
    """Back plane y=0. Base 48x24 half round, body 16 deep, 4L axle gives 32 total."""
    half = C.circle(24, 64) ^ C.square([48, 24]).translate([-24, -24])
    corners = C.circle(16, 64).translate([-8, 0]) + C.circle(16, 64).translate([8, 0])
    body = (corners + C.square([16, 32], True)) ^ C.square([48, 16]).translate([-24, -16])
    crown = (ycyl(0, 57.6 - 28, -10, 0, 37.4) ^ box(-24, 24, -10, 0, 57.6, 70))
    ax = 41.0
    out = [(half.extrude(3.2), BROWN), (body.extrude(54.4).translate([0, 0, 3.2]) + crown, TAN),
           (ycyl(0, ax, -19.2, -16.01, 24), BLACK), (ycyl(0, ax, -32, -19.2, 8), BLACK),
           (ycyl(0, 11, -18.5, -16, 4), BLACK)]
    for i, col in enumerate(HOUSES):
        a = 90 * i + 20
        t = box(-8, 8, -22.4, -19.2, 8.2, 24)
        q = ycyl(0, 0, -21, -19.2, 17) ^ box(8, 30, -30, 0, 8, 30)
        for s in (t, q):
            out.append((s.rotate([0, a, 0]).translate([0, 0, ax]), col))
    return out


def hourglass():
    """Centered on the 48x16 base; the two clock wheels overhang -x."""
    out = [(box(-24, 24, -8, 8, 0, 3.2), BROWN), (box(-24, 24, -8, 8, 3.2, 6.4), GOLD),
           (box(-24, 24, -8, 8, 51.6, 54.8), GOLD), (box(-24, 24, -8, 8, 54.8, 58), BROWN)]
    for x in (-20, 20):
        out.append((cyl(x, 0, 6.4, 51.6, 3.2) + cyl(x, 0, 6.4, 9.6, 4), GOLD))
    for x, c in zip((-12, -4, 4, 12), HOUSES):
        out += [(cyl(x, 0, 6.4, 16, 3.9), c), (cyl(x, 0, 16, 39, 3), '#e8eef0'),
                (cyl(x, 0, 39, 48.4, 3.9), c), (cyl(x, 0, 48.4, 51.6, 3.9), GOLD)]
    out.append((box(-29, -24, -4, 4, 12, 44), DARK))
    for z in (20, 36):
        d = M.cylinder(3, 7.5) - M.cylinder(5, 5.6).translate([0, 0, -1])
        d += box(-6, 6, -.8, .8, 0, 3) + box(-.8, .8, -6, 6, 0, 3)
        out.append((d.rotate([0, 90, 0]).translate([-32, 0, z]), BLACK))
    return out


def table():
    out = [(box(-24, 24, -16, -8, 3.2, 6.4) + box(-24, 24, 8, 16, 3.2, 6.4)
            + box(-24, -16, -16, 16, 0, 3.2) + box(16, 24, -16, 16, 0, 3.2)
            + box(-24, 24, -8, 8, 12.8, 16), BROWN),
           (box(-24, -16, -8, 8, 3.2, 12.8) + box(16, 24, -8, 8, 3.2, 12.8), '#8a4a2a')]
    for x, y in ((-20, -4), (20, 4)):
        out.append((cyl(x, y, 16, 18, 4) + cyl(x, y, 18, 24, 1.6) + cyl(x, y, 24, 33, 3, 4.6), GOLD))
    out += [(cyl(-8, 0, 16, 19.2, 8) + cyl(8, 0, 16, 19.2, 8), GREY),
            (ball(5).scale([1.5, .9, .8]).translate([-8, 0, 22]), '#a4552a'),
            (ball(3.6).translate([5, -2, 22]), GREEN),
            (ball(3.6).translate([11, 1, 22]) + ball(3).translate([8, 4, 23]), RED)]
    return out


def stool():
    legs = union(cyl(x, y, 0, 10, 1.8) for x in (-4, 4) for y in (-4, 4))
    return [(legs + cyl(0, 0, 10, 14, 12), BROWN)]


def fig(kind):
    robe = '#1d5a38' if kind == 'mcg' else '#2b2b30'
    leg = 16 if kind == 'mcg' else 9.6
    out = []
    if kind == 'mcg':
        out.append((M.hull(box(-8, 8, -7, 5, 0, 1) + box(-7.8, 7.8, -4, 4, 15, 16)), robe))
    else:
        out.append((box(-7.8, -.2, -4, 4, 0, leg) + box(.2, 7.8, -4, 4, 0, leg), BLACK))
    z = leg
    out.append((M.hull(box(-7.8, 7.8, -3.9, 3.9, z, z+1) + box(-5.6, 5.6, -3.6, 3.6, z+11.5, z+12.8)), robe))
    for s in (-1, 1):
        out.append((M.hull(ball(2.3).translate([s*7.6, 0, z+10]) + ball(2.2).translate([s*9.6, -3, z+4])), robe))
        out.append((ball(2.2).translate([s*9.8, -5, z+2.5]), SKIN))
    h = z + 12.8
    out.append((cyl(0, 0, h, h+9, 5), SKIN))
    if kind == 'mcg':
        out += [(cyl(0, 0, h+7, h+8.4, 10.5) + cyl(0, 0, h+8.4, h+24, 6.2, .8), BLACK)]
    elif kind == 'hat':
        out += [(cyl(0, 0, h+6, h+8, 9) + cyl(0, 0, h+8, h+17, 6.6, 3.6)
                 + cyl(0, 0, 0, 9, 3.6, .8).rotate([0, 18, 0]).translate([0, 0, h+16.5]), '#63381f')]
    else:
        col = {'hermione': '#7a3e1d', 'draco': '#ecd57a', 'harry': '#1b1b1d'}[kind]
        hair = ball(6.4).translate([0, .8, h+7]) - box(-4.4, 4.4, -9, -3.4, h-2, h+8)
        if kind == 'hermione':
            hair += M.hull(box(-6.4, 6.4, 1, 5.5, h-4, h-3) + box(-5.8, 5.8, 1, 5.5, h+7, h+8))
        out.append((hair, col))
    return out


def cat():
    b = box(-5, 5, -2.4, 2.4, 5, 11) + box(-7.5, -3, -2.6, 2.6, 9, 15)
    for x in (-4, 4):
        for y in (-1.6, 1.6):
            b += cyl(x, y, 0, 6, 1.1)
    for y in (-1.6, 1.6):
        b += cyl(-5.2, y, 15, 17.5, 1.2, .2)
    tail = M.hull(ball(1.2).translate([5, 0, 10]) + ball(1.2).translate([8, 0, 14]))
    tail += M.hull(ball(1.2).translate([8, 0, 14]) + ball(1.2).translate([6.6, 0, 19]))
    return [(b + tail, CYAN)]


GROUPS = []  # one solid per placed LEGO build, for collision checks


def place(parts, x, y, z, rz=0, rx=0):
    out = [(m.rotate([rx, 0, 0]).rotate([0, 0, rz]).translate([x, y, z]), c) for m, c in parts]
    GROUPS.append(union(m for m, _ in out))
    return out


# ---------- footprints to cut, origin matching each LEGO part ----------
def cut_tower(d=3):
    c = CLEAR
    half = (C.circle(24 + c, 64) ^ C.square([60, 60]).translate([-30, -60])) + C.square([48 + 2*c, c]).translate([-24-c, 0])
    return half.extrude(20).translate([0, 0, -d])
def cut_rect(w, dp, d=2):
    return box(-w/2-CLEAR, w/2+CLEAR, -dp/2-CLEAR, dp/2+CLEAR, -d, 20)
def cut_hourglass(d=2): return cut_rect(48, 16, d)
def cut_table(d=2): return cut_rect(48, 32, d)
def cut_stool(d=1.6): return cut_rect(12, 12, d)
def cut_fig(d=2): return cut_rect(16, 8, d)
def cut_mcg(d=2): return box(-8.5, 8.5, -7.5, 5.5, -d, 20)
def cut_cat(d=1.6): return cut_rect(11, 6, d)


class Concept:
    def __init__(self): self.printed, self.lego, self.dims, self.notes = [], [], [], []


def proposal_a():
    """Stepped display stage."""
    p = Concept()
    W, D = 176, 116
    s = rounded(W, D, 6, 5).translate([0, D/2, 0])
    s += rounded(W, 82, 16, 4).translate([0, D-41, 0])
    s += rounded(W, 44, 30, 4).translate([0, D-22, 0])
    for i in range(11):  # blind arcade in both risers
        x = -75 + 15*i
        s -= lancet(9, 11, 3).translate([x, D-44-1.8, 17.3])
        s -= lancet(9, 7.8, 3).translate([x, D-82-1.8, 6.6])
    spots = [(tower(), cut_tower(), -40, D-5, 30, 3), (hourglass(), cut_hourglass(), 50, D-20, 30, 2),
             (table(), cut_table(), 50, D-63.5, 16, 2), (stool(), cut_stool(), 0, D-62, 16, 1.6),
             (fig('draco'), cut_fig(), -66, D-62, 16, 2), (cat(), cut_cat(), -36, D-62, 16, 1.6),
             (fig('mcg'), cut_mcg(), -62, 17, 6, 2), (fig('hat'), cut_fig(), -20, 17, 6, 2),
             (fig('hermione'), cut_fig(), 22, 17, 6, 2)]
    for part, cut, x, y, z, d in spots:
        s -= cut.translate([x, y, z]); p.lego += place(part, x, y, z-d)
    p.printed = [(s, '#8b8f98')]
    p.dims = [((-88, -8, 0), (88, -8, 0), '176 mm'), ((96, 0, 0), (96, D, 0), '116 mm'), ((-94, D, 0), (-94, D, 30), '30 mm')]
    return p


def proposal_b():
    """Wall shelf with a gothic window back panel. Prints flat on its back."""
    p = Concept()
    W, H, T = 174, 172, 5
    s = box(-W/2, W/2, -T, 0, 0, 128) + lancet(78, 172, T).translate([0, -T, 0])
    for x in (-62, 62):
        s += lancet(50, 154, T).translate([x, -T, 0])
    for x, w, z, h in ((0, 54, 116, 46), (-62, 32, 116, 28), (62, 32, 116, 28)):
        win = lancet(w, h, 20).translate([x, -12, z])
        bars = box(x-1.5, x+1.5, -T, 0, z, z+h) + box(x-w/2, x+w/2, -T, 0, z+h*.42-1.5, z+h*.42+1.5)
        s = s - win + (bars ^ win)
    s += box(-W/2, W/2, -50, 0, 0, 8)                 # main shelf
    s += box(-W/2, W/2, -30, 0, 80, 85)              # figure ledge
    for x in (-W/2+2, W/2-2):                         # end gussets, both shelves
        g = C([[(0, 0), (-46, 0), (0, 30)]]).extrude(4).rotate([90, 0, 90]).translate([x-2, 0, 7.9])
        g2 = C([[(0, 0), (-28, 0), (0, -28)]]).extrude(4).rotate([90, 0, 90]).translate([x-2, 0, 80.1])
        s += g + g2
    for x in (-76, 76):                               # screw holes above the figure ledge
        s -= ycyl(x, 98, -20, 5, 2.3) + M.cylinder(3, 4.6, 2.3).rotate([-90, 0, 0]).translate([x, -T-.01, 98])
    spots = [(tower(), cut_tower(), -2, -8, 8, 3), (hourglass(), cut_hourglass(), 58, -22, 8, 2), (table(), cut_table(), -55, -25, 8, 2)]
    for part, cut, x, y, z, d in spots:
        s -= cut.translate([x, y, z]); p.lego += place(part, x, y, z-d)
    for k, x in (('draco', -50), ('hermione', 20)):
        s -= cut_fig(1.6).translate([x, -16.5, 85]); p.lego += place(fig(k), x, -16.5, 83.4)
    s -= cut_stool().translate([-15, -17.8, 85]) + cut_cat().translate([-75, -13, 85])
    p.lego += place(stool(), -15, -17.8, 83.4) + place(fig('hat'), -15, -17.8, 97.4) + place(cat(), -75, -13, 83.4)
    s -= cut_mcg(1.6).translate([52, -16.5, 85]); p.lego += place(fig('mcg'), 52, -16.5, 83.4)
    p.printed = [(s, '#8b8f98')]
    p.dims = [((-87, -56, 0), (87, -56, 0), '174 mm'), ((96, -50, 0), (96, 0, 0), '50 mm'), ((-96, 0, 0), (-96, 0, 172), '172 mm')]
    return p


def proposal_c():
    """Sorting game base: tower locked for spinning, four house-point lanes with pegs."""
    p = Concept()
    W, D = 176, 126
    prof = C([[(0, 0), (D, 0), (D, 20), (D-44, 20), (D-48, 18), (0, 7)]])
    s = prof.extrude(W).rotate([90, 0, 90]).translate([-W/2, 0, 0])
    keep = rounded(W, D, 60, 5).translate([0, D/2, 0]); s = s ^ keep
    slope = math.degrees(math.atan2(11, D-48))
    def on_slope(m, x, y): return m.rotate([slope, 0, 0]).translate([x, y, 7 + 11*y/(D-48)])
    s -= cut_tower(6).translate([-46, D-5, 20])
    # Low heel strip behind the tower resists the push of a spin.
    s += box(-66, -26, D-4.4, D-1, 19.9, 32)
    s -= cut_hourglass(3).translate([50, D-20, 20])
    for i, c in enumerate(HOUSES):
        y = 13 + 17*i
        rail = on_slope(rounded(166, 13, 2.4, 2).translate([0, 0, -1.2]), 0, y)
        pocket = on_slope(rounded(166.4, 13.4, 8, 2.2).translate([0, 0, -1.2]), 0, y)
        holes = union(on_slope(cyl(0, 0, -5, 9, 2.6), -75+15*k, y) for k in range(11))
        s = s - pocket - holes
        p.printed.append((rail - holes, c))
        k = (6, 3, 8, 5)[i]
        peg = cyl(0, 0, -4.4, 1.2, 2.3) + cyl(0, 0, 1.2, 2.8, 6) + cyl(0, 0, 2.8, 15, 4.2, .9)
        p.printed.append((on_slope(peg, -75+15*k, y), '#6b4327'))
    p.lego += place(tower(), -46, D-5, 14) + place(hourglass(), 50, D-20, 17)
    p.printed.insert(0, (s, '#8b8f98'))
    p.dims = [((-88, -8, 0), (88, -8, 0), '176 mm'), ((96, 0, 0), (96, D, 0), '126 mm'), ((-94, D, 0), (-94, D, 20), '20 mm')]
    return p


def proposal_d():
    """Travel case: every sub-build has its own bay; friction lid."""
    p = Concept()
    W, D, H = 170, 136, 39
    s = rounded(W, D, H, 6).translate([0, 0, 0])
    F = 2
    def bay(x0, x1, y0, y1, floor=F):
        return rounded(x1-x0, y1-y0, 60, 2).translate([(x0+x1)/2, (y0+y1)/2, floor])
    x0 = -W/2 + 2.4; y1 = D/2 - 2.4
    bays = {'tower': (x0, x0+51, y1-71, y1), 'glass': (x0+53, x0+113, y1-71, y1),
            'table': (x0+115, W/2-2.4, y1-36, y1), 'small': (x0+115, W/2-2.4, y1-71, y1-38)}
    floors = {'tower': F, 'glass': 19, 'table': F, 'small': 16}
    for k, b in bays.items(): s -= bay(*b, floor=floors[k])
    fy0, fy1 = -D/2+2.4, y1-73
    fx = [x0 + i*28.2 for i in range(5)]
    for i in range(4): s -= bay(fx[i], fx[i]+26.2, fy0, fy1, 22)
    s -= bay(fx[4], W/2-2.4, fy0, fy1, 4)
    for x in (fx[1]-1, fx[3]-1): s -= ycyl(x, H+2, fy0+18, fy0+40, 11)   # finger scoops
    s -= ycyl(x0+52, H+4, y1-46, y1-22, 13)
    cx = lambda b: (b[0]+b[1])/2
    t = bays['tower']; p.lego += place(tower(), cx(t), t[2]+2, F+.05, 0, -90)
    g = bays['glass']; p.lego += place(hourglass(), cx(g)+4, g[2]+6, 19+8.1, 0, -90)
    b = bays['table']; p.lego += place(table(), cx(b), (b[2]+b[3])/2, F+.05)
    b = bays['small']; p.lego += place(stool(), b[0]+15, (b[2]+b[3])/2, 16.05) + place(cat(), b[0]+38, (b[2]+b[3])/2, 16.05)
    for i, k in enumerate(('hat', 'mcg', 'draco', 'hermione')):
        p.lego += place(fig(k), fx[i]+13.1, fy0+2.5, 22 + (10.6 if k == 'mcg' else 9.2 if k == 'hat' else 7.4), 0, -90)
    p.printed = [(s, '#8b8f98')]
    LW, LD = W+4.4, D+4.4
    lid = rounded(LW, LD, 14.5, 8) - rounded(W+.6, D+.6, 20, 6.3).translate([0, 0, -8 ])
    lid = lid - (rounded(LW-20, LD-20, 1, 5) - rounded(LW-24, LD-24, 3, 4).translate([0, 0, -1])).translate([0, 0, 13.7])
    p.lid = lid
    p.dims = [((-85, -76, 0), (85, -76, 0), '170 mm'), ((93, -68, 0), (93, 68, 0), '136 mm'), ((-92, 68, 0), (-92, 68, 39), '39 mm')]
    return p


def mesh(m, c):
    g = m.to_mesh(); v = np.asarray(g.vert_properties, np.float32)[:, :3]; f = np.asarray(g.tri_verts)
    return {'c': c, 'p': base64.b64encode(v[f].astype('<f4').tobytes()).decode()}


def report(name, p):
    solid = union(m for m, _ in p.printed)
    b = solid.bounding_box(); size = [round(b[i+3]-b[i], 1) for i in range(3)]
    hits = [(c, round((m ^ solid).volume(), 2)) for m, c in p.lego if (m ^ solid).volume() > .05]
    clash = [(i, j, round((GROUPS[i] ^ GROUPS[j]).volume(), 1)) for i in range(len(GROUPS)) for j in range(i)
             if (GROUPS[i] ^ GROUPS[j]).volume() > .05]
    n = len(p.printed[0][0].decompose())
    print(f'{name}: {size} mm, body solids {n}, volume {solid.volume()/1000:.0f} cm3, LEGO/print overlaps {hits}, LEGO/LEGO {clash}')
    assert n == 1 and not hits and not clash
    return size


TITLES = {
 'a': ('Proposal 1', 'Great Hall stage', 'Three stepped tiers, a shallow pocket for every build and figure'),
 'b': ('Proposal 2', 'Gothic window wall shelf', 'Prints flat on its back, hangs on two screws'),
 'c': ('Proposal 3', 'Sorting game base', 'Holds the tower while you spin; four 0–10 house-point lanes'),
 'd': ('Proposal 4', 'Travel case', 'One bay per build, with a push-on lid'),
}
VIEW = {'a': (-22, 30), 'b': (-24, 16), 'c': (-20, 36), 'd': (-18, 50)}


def render(key, p, three):
    chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
    extra = [mesh(p.lid.rotate([78, 0, 0]).translate([0, 98, 69]), '#a9adb6')] if hasattr(p, 'lid') else []
    data = {'printed': [mesh(*q) for q in p.printed], 'lego': [mesh(*q) for q in p.lego], 'extra': extra,
            'dims': p.dims, 'title': TITLES[key], 'view': VIEW[key]}
    html = (HERE / 'viewer.html').read_text().replace('/*THREE*/', three).replace('/*DATA*/', 'const DATA=' + json.dumps(data))
    with tempfile.TemporaryDirectory() as t:
        f = Path(t) / 'v.html'; f.write_text(html)
        subprocess.run([chrome, '--headless=new', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--hide-scrollbars',
                        f'--user-data-dir={t}/profile', '--window-size=1600,900', '--virtual-time-budget=8000',
                        f'--screenshot={HERE}/proposal-{key}.png', f.as_uri()], check=True, stderr=subprocess.DEVNULL, timeout=120)


if __name__ == '__main__':
    three = urllib.request.urlopen('https://unpkg.com/three@0.160.1/build/three.min.js').read().decode()
    for key, make in zip('abcd', (proposal_a, proposal_b, proposal_c, proposal_d)):
        if len(sys.argv) > 1 and key not in sys.argv[1]: continue
        GROUPS.clear(); p = make(); report(key, p)
        if hasattr(p, 'lid'): print('  lid', [round(p.lid.bounding_box()[i+3]-p.lid.bounding_box()[i], 1) for i in range(3)])
        render(key, p, three)
