"""Gothic wall shelf for LEGO 76460: a panel printed on its back plus six slide-in stud plates."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'shared'))
from set76460 import *
from drawing import render, Plan

W, H, T = 174, 172, 5            # panel
PLATE_T, LEAN, SLIP = 3.2, 1.2, 0.25   # stud plate thickness, dovetail overlap, clearance per face
BACK = -7                        # closed back end of the grooves; they open at the front
END, RIB = 2.0, 2.0              # narrowest wall at the ends and between plates
SCREWS = [(-76, 101), (76, 101)]
SHELVES = [
    dict(top=9, thick=9, depth=50, ribs=(-30.5, 27.5), names=('table', 'tower', 'hourglass'),
         spots=[('table', -58, -27, 0), ('tower', -3, -10.6, 0), ('hourglass', 58, -27, 0)]),
    dict(top=85, thick=7, depth=33, ribs=(-31, 33), names=('cat-draco', 'stool-hermione', 'mcgonagall'),
         spots=[('cat', -68, -18, 90), ('draco', -46, -18, 0), ('stool', -15, -18, 0), ('hermione', 17, -18, 0),
                ('mcgonagall', 54, -22, 0)]),
]


def bays(shelf):
    """x range at the bottom of each plate groove."""
    edges = [-W/2+END-RIB/2, *shelf['ribs'], W/2-END+RIB/2]
    return [(a+RIB/2, b-RIB/2) for a, b in zip(edges, edges[1:])]


def dovetail(x0, x1, y0, y1, top, slip=0):
    """Constant section along y, so the groove prints cleanly with the panel on its back."""
    a, b = x0+slip, x1-slip
    low = -PLATE_T if slip else -PLATE_T-SLIP
    c = C([[(a, low), (b, low), (b, -LEAN), (b-LEAN-.01, .01), (a+LEAN+.01, .01), (a, -LEAN)]])
    return c.extrude(y1-y0).rotate([90, 0, 0]).translate([0, y1, top])


def ridge(x0, x1, y, z, half, h):
    """Low 45 degree ridge along x that clicks into a notch under each plate."""
    c = C([[(-half-h, -.01), (half+h, -.01), (half, h), (-half, h)]])
    return c.extrude(x1-x0).rotate([90, 0, 90]).translate([x0, y, z])


def make():
    s = box(-W/2, W/2, -T, 0, 0, 126) + lancet(78, H, T).translate([0, -T, 0])
    for x in (-62, 62):
        s += lancet(50, 154, T).translate([x, -T, 0])
    for x, w, z, h in ((0, 54, 116, 46), (-62, 32, 116, 28), (62, 32, 116, 28)):
        win = lancet(w, h, 20).translate([x, -12, z])
        bars = box(x-1.5, x+1.5, -T, 0, z, z+h) + box(x-w/2, x+w/2, -T, 0, z+h*.42-1.5, z+h*.42+1.5)
        s = s - win + (bars ^ win)
    a, plates = Assembly(), []
    for shelf in SHELVES:
        top, front = shelf['top'], -shelf['depth']
        s += box(-W/2, W/2, front, 0, top-shelf['thick'], top)
        for (x0, x1), name in zip(bays(shelf), shelf['names']):
            s -= dovetail(x0, x1, front-1, BACK, top)
            s += ridge(x0+6, x1-6, front+6, top-PLATE_T-SLIP, .6, .45)
            p = dovetail(x0, x1, front, BACK-SLIP, top, SLIP) - box(-W, W, front-9, 9, top, top+1)
            p -= ridge(x0-1, x1+1, front+6, top-PLATE_T, .9, .55)
            for spot in shelf['spots']:
                if x0 < spot[1] < x1:
                    p = a.put(p, spot[0], spot[1], spot[2], top, spot[3])
            plates.append((name, top, p))
    for x, z in SCREWS:          # 4.6 mm holes with room for a countersunk head
        s -= ycyl(x, z, -20, 5, 2.3) + ycyl(x, z, -T-.01, -T+2.6, 4.8, 2.2)
    a.loose('harry', move(figure('harry'), -15, -18, 85-SOCKET_DEPTH+16))
    return s, plates, a


if __name__ == '__main__':
    s, plates, a = make()
    for name, _, p in plates:
        clash = (p ^ s).volume()
        assert clash < .5, (name, clash)
        assert (p.translate([0, 0, SLIP+.5]) ^ s).volume() > 5, f'{name} is not held down'
    a.check(s + union(p for _, _, p in plates))
    write_stl(HERE / '76460-wall-shelf-panel.stl', s.rotate([-90, 0, 0]))
    for name, top, p in plates:
        write_stl(HERE / f'76460-wall-shelf-plate-{name}.stl', p.translate([0, 0, PLATE_T-top]))
    lit = '#b9a06a'
    dims = [((-97, 0, 0), (-97, 0, 172), '172 mm'), ((97, -50, 0), (97, 0, 0), '50 mm'), ((-87, 0, 180), (87, 0, 180), '174 mm')]
    slid = [(p.translate([0, -48 if t < 50 else -34, 0]), lit) for _, t, p in plates]
    render(HERE / '76460-wall-shelf-preview.png', 'Gothic wall shelf', 'LEGO 76460 · panel prints on its back, six stud plates print flat and slide in', [
        dict(rect=[20, 110, 900, 740], solids=[(s, '#8b8f98')] + [(p, lit) for _, _, p in plates], lego=a.lego(), view=(-20, 14), cap='With the set in place'),
        dict(rect=[930, 180, 660, 660], solids=[(s, '#8b8f98')] + slid, dims=dims, view=(-26, 32), cap='Stud plates slide in from the front')])
    d = Plan('Wall shelf: stud plates and cross-section', W, 116)
    for shelf, dy, label in ((SHELVES[0], 52, 'Lower shelf'), (SHELVES[1], 113, 'Upper ledge')):
        d.outline(box(-W/2, W/2, -shelf['depth'], 0, 0, 1), [.5], (0, dy))
        for name, top, plate in plates:
            if top == shelf['top']:
                d.outline(plate, [top-2, top-.05], (0, dy), '#e9dcb8')
        for name, x, y, rz in shelf['spots']:
            d.seat(name, x, y+dy, rz)
        d.dim((96, dy-shelf['depth']), (96, dy), str(shelf['depth']), 'v')
        d.text(-W/2, dy-shelf['depth']-6, label + ', wall side at top', 'start')
    for name, x, y in (('Table', -58, 25), ('Wheel tower', -3, 11), ('Hourglasses', 58, 11), ('Cat', -64, 86), ('Draco', -46, 86),
                       ('Stool, Harry', -15, 83.5), ('Hermione', 17, 86), ('McGonagall', 54, 83.5)):
        d.text(x, y, name)
    d.dim((-87, -12), (87, -12), '174')
    d.section(s, [q for _, _, q in plates], 54, 'Cross-section, wall at left. Screw holes: 4.6 mm, 101 mm above the bottom edge, 152 mm apart',
              [(0, 172, 'v', '172'), (9, 78, 'gap', '69')])
    d.save(HERE / '76460-wall-shelf-dimensions.svg')
