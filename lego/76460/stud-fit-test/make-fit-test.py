"""Small gauge: four stud diameters (4.7-5.0 mm) and four stool-leg sockets (3.5-3.8 mm)."""
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'shared'))
from set76460 import *
from drawing import render, Plan
STUD_SIZES, SOCKET_SIZES = (4.7, 4.8, 4.9, 5.0), (3.5, 3.6, 3.7, 3.8)

if __name__ == '__main__':
    s = rounded(80, 42, 4, 3).translate([0, 21, 0])
    for i, (d, h) in enumerate(zip(STUD_SIZES, SOCKET_SIZES)):
        x = -29 + 19.3*i
        s += union(stud(x+a, 30+b, d).translate([0, 0, 4]) for a, b in STOOL_LEGS)
        s -= union(cyl(x+a, 12+b, 4-SOCKET_DEPTH, 5, h/2) for a, b in STOOL_LEGS)
        s -= union(cyl(x-4.5+3*k, 3.2, 3.2, 5, .9) for k in range(i+1))   # 1-4 dots mark the size
    write_stl(HERE / '76460-stud-fit-test.stl', s)
    render(HERE / '76460-stud-fit-test-preview.png', 'Stud fit test', 'LEGO 76460 · print this first', [
        dict(rect=[150, 130, 1300, 700], solids=[(s, '#8b8f98')], view=(-12, 48), cap='One to four dots: studs 4.7, 4.8, 4.9, 5.0 mm and sockets 3.5, 3.6, 3.7, 3.8 mm',
             dims=[((-40, -4, 0), (40, -4, 0), '80 mm'), ((44, 0, 0), (44, 42, 0), '42 mm')])])
