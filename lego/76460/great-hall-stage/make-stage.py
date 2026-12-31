"""Great Hall stage for LEGO 76460: STL, fit check, picture and dimension drawing."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'shared'))
from set76460 import *
from drawing import render, Plan

W, D = 176, 116
T1, T2, T3 = 6, 16, 30           # tier heights
Y2, Y3 = 34, 72                  # where tiers 2 and 3 start
SPOTS = [('tower', -40, D-5, T3, 0), ('hourglass', 50, D-20, T3, 0), ('table', 50, 53, T2, 0), ('stool', 0, 53, T2, 0),
         ('draco', -66, 53, T2, 0), ('cat', -42, 53, T2, 90), ('mcgonagall', -30, 12, T1, 0), ('hermione', 30, 16, T1, 0)]


def make():
    s = rounded(W, D, T1, 5).translate([0, D/2, 0])
    s += rounded(W, D-Y2, T2, 4).translate([0, (D+Y2)/2, 0]) + rounded(W, D-Y3, T3, 4).translate([0, (D+Y3)/2, 0])
    for i in range(11):          # blind arches, 1.2 mm deep
        x = -75 + 15*i
        s -= lancet(9, 10.5, 3).translate([x, Y3-1.8, T2+1.6]) + lancet(9, 7.9, 3).translate([x, Y2-1.8, T1+1])
    a = Assembly()
    for name, x, y, z, rz in SPOTS:
        s = a.put(s, name, x, y, z, rz)
    a.loose('harry', move(figure('harry'), 0, 53, T2-SOCKET_DEPTH+16))
    return s, a


if __name__ == '__main__':
    s, a = make()
    write_stl(HERE / '76460-great-hall-stage.stl', s)
    a.check(s)
    dims = [((-88, -8, 0), (88, -8, 0), '176 mm'), ((97, 0, 0), (97, D, 0), '116 mm'), ((-95, D, 0), (-95, D, 30), '30 mm')]
    render(HERE / '76460-great-hall-stage-preview.png', 'Great Hall stage', 'LEGO 76460 · studs and indents hold every build', [
        dict(rect=[20, 110, 1000, 740], solids=[(s, '#8b8f98')], lego=a.lego(), view=(-20, 28), cap='With the set in place'),
        dict(rect=[1030, 270, 560, 520], solids=[(s, '#8b8f98')], dims=dims, view=(-20, 48), cap='Printed part')])
    p = Plan('Great Hall stage: top view and side profile', W, D)
    p.outline(s, [T1-.1, T2-.1, T3-.1], (0, 0))
    for name, x, y, z, rz in SPOTS: p.seat(name, x, y, rz)
    for name, x, y in (('Wheel tower', -40, 80.5), ('Hourglasses', 50, 83), ('Table', 50, 53), ('Stool, Harry', 0, 38.5), ('Draco', -66, 45), ('Cat', -38, 45),
                       ('McGonagall', -30, 5), ('Hermione', 30, 9)): p.text(x, y, name)
    p.dim((-88, -8), (88, -8), '176'); p.dim((96, 0), (96, D), '116', 'v')
    p.dim((-96, 0), (-96, Y2), '34', 'v'); p.dim((-96, Y2), (-96, Y3), '38', 'v'); p.dim((-96, Y3), (-96, D), '44', 'v')
    p.profile([(0, 0), (D, 0), (D, T3), (Y3, T3), (Y3, T2), (Y2, T2), (Y2, T1), (0, T1)],
              [(4, T1, '6'), (Y2+5, T2, '16'), (Y3+5, T3, '30')], 'Side profile, front at left')
    p.save(HERE / '76460-great-hall-stage-dimensions.svg')
