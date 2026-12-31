"""Travel case for LEGO 76460: tray with fitted bays and a push-on lid."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'shared'))
from set76460 import *
from drawing import render, Plan

WALL, GAP = 2.4, 2.0             # outer and inner walls
W, D, H = 172, 126, 36
LID_GAP, LID_WALL, LID_TOP, LID_SKIRT = .3, 2.0, 2.0, 10
RIB = .45                        # grip ribs; .15 mm more than the lid gap
X, Y = -W/2+WALL, D/2-WALL
ROW = 69
YF1 = Y-ROW-GAP
BAYS = {                         # x0, x1, y0, y1, floor height
    'tower': (X, X+52, Y-ROW, Y, 2.4),
    'hourglass': (X+54, X+115, Y-ROW, Y, 17.6),
    'table': (X+117, W/2-WALL, Y-34, Y, 2.8),
    'small': (X+117, W/2-WALL, Y-ROW, Y-36, 9.6),
    'extras': (X+4*28.4, W/2-WALL, -D/2+WALL, YF1, 2.4),
}
PEOPLE = ['harry', 'mcgonagall', 'draco', 'hermione']
for i, who in enumerate(PEOPLE): BAYS[who] = (X+28.4*i, X+28.4*i+26.4, -D/2+WALL, YF1, 6.0)


def make():
    s = rounded(W, D, H, 6)
    for x0, x1, y0, y1, z in BAYS.values():
        s -= rounded(x1-x0, y1-y0, 60, 1.5).translate([(x0+x1)/2, (y0+y1)/2, z])
    for i in range(3):           # finger scoops between the figures and beside the two big builds
        s -= ycyl(BAYS[PEOPLE[i+1]][0]-1, H+3, -D/2+18, -D/2+38, 11) ^ box(-W, W, -D, D, 0, H+1)
    s -= ycyl(X+53, H+5, Y-46, Y-22, 14)
    a = Assembly()
    x, y = mid_of('table'); s = a.put(s, 'table', x, y, 2.8)
    b = BAYS['small']; y = (b[2]+b[3])/2
    s = a.put(s, 'stool', b[0]+13.5, y, 9.6); s = a.put(s, 'cat', b[0]+44.5, y, 9.6, 90)
    b = BAYS['tower']; a.loose('tower', move(tower(), (b[0]+b[1])/2, b[2]+.9, b[4]+.05, rx=-90))
    b = BAYS['hourglass']; a.loose('hourglass', move(hourglass(), b[1]-24.8, b[2]+5, b[4]+8.05, rx=-90))
    for who in PEOPLE:
        b, f = BAYS[who], figure(who)
        back = max(t[..., 1].max() for t, _ in f)
        a.loose(who, move(f, (b[0]+b[1])/2, b[2]+1, b[4]+back+.05, rx=-90))
    for x in (-60, -20, 20, 60):
        for side in (-1, 1): s += cyl(x, side*(D/2-1.05), H-8.5, H-1.5, 1.5) + cyl(x, side*(D/2-1.05), H-1.5, H-.5, 1.5, 1)
    lid = rounded(W+2*(LID_GAP+LID_WALL), D+2*(LID_GAP+LID_WALL), LID_TOP+LID_SKIRT, 8.3)
    lid -= rounded(W+2*LID_GAP, D+2*LID_GAP, 30, 6.3).translate([0, 0, LID_TOP])
    for x in (-50, -25, 0, 25, 50):   # shallow arches on the outside, printed against the bed
        lid -= flat_arch(x)
    return s, lid, a


def mid_of(name):
    b = BAYS[name]
    return (b[0]+b[1])/2, (b[2]+b[3])/2


def flat_arch(x):
    """Pointed arch drawn as a 1.2 mm wide groove, so nothing wide bridges over the bed."""
    a = lancet(18, 78, .6) - lancet(15.6, 75.6, 2).translate([0, -.5, 1.2])
    return a.rotate([-90, 0, 0]).translate([0, -39, .59]).rotate([0, 0, 180]).translate([x, 0, 0])


if __name__ == '__main__':
    s, lid, a = make()
    lid_on = lid.rotate([180, 0, 0]).translate([0, 0, H+LID_TOP])
    grip = (lid_on ^ s).volume()
    print(f'  grip rib interference {grip:.1f} mm3'); assert 0 < grip < 60
    a.check(s)
    for name, parts, _ in a.items:
        top = max(t[..., 2].max() for t, _ in parts); assert top < H - .3, (name, top)
        print(f'  {name}: {H-top:.1f} mm below the lid')
    write_stl(HERE / '76460-travel-case-tray.stl', s)
    write_stl(HERE / '76460-travel-case-lid.stl', lid)
    dims = [((-86, -72, 0), (86, -72, 0), '172 mm'), ((95, -63, 0), (95, 63, 0), '126 mm'), ((-94, -63, 0), (-94, -63, 36), '36 mm')]
    stand = lid_on.translate([0, 0, -H]).rotate([80, 0, 0]).translate([0, 86, 66])
    render(HERE / '76460-travel-case-preview.png', 'Travel case', 'LEGO 76460 · one fitted bay per build, push-on lid', [
        dict(rect=[20, 110, 1000, 740], solids=[(s, '#8b8f98'), (stand, '#a9adb6')], lego=a.lego(), view=(-14, 48), cap='With the set packed'),
        dict(rect=[1030, 270, 560, 520], solids=[(s, '#8b8f98')], dims=dims, view=(-14, 52), cap='Printed tray')])
    p = Plan('Travel case tray: top view with bay sizes', W, D)
    p.outline(s, [1, H-13, H-.6], (0, D/2))
    for name, x, y, rz in (('table', *mid_of('table'), 0), ('stool', BAYS['small'][0]+13.5, (BAYS['small'][2]+BAYS['small'][3])/2, 0), ('cat', BAYS['small'][0]+44.5, (BAYS['small'][2]+BAYS['small'][3])/2, 90)): p.seat(name, x, y+D/2, rz)
    title = dict(tower='Wheel tower', hourglass='Hourglasses', table='Table', small='', extras='Wands, spare parts', harry='Harry', mcgonagall='McGonagall', draco='Draco', hermione='Hermione')
    for k, b in BAYS.items():
        x, y = (b[0]+b[1])/2, (b[2]+b[3])/2+D/2
        if k == 'small': p.text(x, b[2]+D/2+2.5, 'Stool and cat, 50.2 × 33'); continue
        p.text(x, y+2, title[k]); p.text(x, y-4, f'{b[1]-b[0]:.3g} × {b[3]-b[2]:.3g}')
    p.dim((-86, -8), (86, -8), '172'); p.dim((95, 0), (95, D), '126', 'v')
    p.note('Tray 36 mm high. Lid 176.6 × 130.6 × 12 mm; its 10 mm skirt slides over the tray rim.')
    p.save(HERE / '76460-travel-case-dimensions.svg')
