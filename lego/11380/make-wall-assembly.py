"""Picture-led assembly sheet for the six-plate LEGO 11380 wall mount."""
from pathlib import Path
from xml.sax.saxutils import escape

out = []
def add(s): out.append(s)
def txt(x,y,s,size=22,weight=400,color='#18324a'):
 add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')
def rect(x,y,w,h,fill,rx=0,stroke='none',sw=1):
 add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def line(x1,y1,x2,y2,color='#344c5e',width=4,dash=''):
 add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" {f"stroke-dasharray={dash!r}" if dash else ""}/>')
def arrow(x1,y1,x2,y2):
 line(x1,y1,x2,y2,'#d05d36',5)
 add(f'<polygon points="{x2},{y2} {x2-13},{y2-9} {x2-13},{y2+9}" fill="#d05d36"/>')
def circ(x,y,r,fill,stroke='none',sw=1):
 add(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def card(n,y,title,subtitle):
 rect(34,y,1132,285,'#ffffff',17,'#d5e0e8',2)
 circ(83,y+47,28,'#183b56');txt(75,y+56,str(n),26,700,'white')
 txt(126,y+49,title,27,700);txt(126,y+79,subtitle,17,400,'#51677a')
def bolt(x,y):
 circ(x,y,7,'#253746');circ(x,y,2,'white')
def arm(x,y,scale=1):
 # wall flange, continuous diagonal shoulder, top shelf, extension and seam
 add(f'<g transform="translate({x} {y}) scale({scale})">')
 rect(0,-95,18,125,'#35647e',3)
 add('<polygon points="18,10 18,-55 155,-45 218,-12 218,0 65,0" fill="#89b4c9" stroke="#35647e" stroke-width="3"/>')
 rect(18,-12,300,17,'#89b4c9',2,'#35647e',2)
 line(170,-12,170,6,'#dd783c',3)
 bolt(184,-4);bolt(198,-4);bolt(212,-4)
 add('</g>')

add('<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="2800" viewBox="0 0 1200 2800">')
add('<style>text{font-family:Arial,Helvetica,sans-serif}</style>')
rect(0,0,1200,2800,'#f3f6f7')
txt(42,56,'LEGO 11380  •  WALL MOUNT',35,700)
txt(42,87,'Assembly guide  /  14 printed pieces  /  6 print plates',20,400,'#526879')
rect(34,107,1132,94,'#e3eff4',12)
txt(55,140,'PARTS',18,700)
txt(55,169,'4 wall arms  +  4 extensions  +  2 axle stands  +  4 rail halves',21)
txt(808,142,'Hardware',18,700)
txt(808,168,'24 M4 bolts + wall fixings*',18)

card(1,220,'Make four identical arms','Repeat ×4. Match the 40 mm half-lap faces; the two layers sit flush.')
arm(80,445,.56);arrow(303,387,385,387)
rect(400,380,150,14,'#89b4c9',2,'#35647e',2);line(465,378,465,399,'#dd783c',3)
txt(625,342,'Overlap 40 mm',20,700)
arm(625,449,1.3)
txt(84,483,'3 M4 through-bolts per joint',18)
txt(625,491,'Use washers + locknuts; drill pilots for M4 clearance.',17)

card(2,525,'Add two arms below each stand','Rear ×2 and front ×2. Attach the stand base at both arm ends.')
arm(85,731,.95);arm(435,731,.95)
rect(360,626,110,75,'#42a5b8',8,'#23647a',3)
arrow(415,704,415,726)
txt(802,627,'Stand base',21,700);txt(802,659,'4 M4 bolts per stand',19)
txt(802,694,'Repeat this pair at the other wheel.',18)
txt(802,728,'Keep both saddles above the wheel path.',18)

card(3,830,'Join the stands with two side rails','One rail on each outer edge. Join the front and rear halves at their lap.')
rect(115,985,155,78,'#42a5b8',7,'#23647a',3);rect(860,985,155,78,'#42a5b8',7,'#23647a',3)
for yy in (991,1052):
 rect(263,yy,365,12,'#377b9d',2);rect(596,yy,271,12,'#377b9d',2)
 line(611,yy-5,611,yy+17,'#dd783c',3);bolt(600,yy+6);bolt(624,yy+6)
txt(114,974,'REAR',18,700);txt(861,974,'FRONT',18,700)
txt(352,1123,'2 bolts per rail lap  •  4 laps bolts total',18)
txt(352,1153,'The stand-end bolts also clamp the rails to the bases.',17,400,'#526879')

card(4,1135,'Mark and fix the four wall flanges','Hold the connected frame level. Four wall fixing holes per flange.')
rect(75,1250,23,135,'#a5acb4');arm(105,1358,1.03)
for x in (100,575,705,1060):
 rect(x,1267,37,96,'#35647e',3)
 for yy in (1290,1340): circ(x+18,yy,4,'white')
txt(589,1410,'16 wall fixings total',20,700)
txt(589,1441,'*Choose screws and anchors for your wall material.',17)

card(5,1440,'Insert the bike, rear axle first','Closed oval on the crank side, facing the room. Tilt to enter it.')
rect(86,1541,22,157,'#a5acb4')
circ(520,1619,75,'none','#263844',12);circ(804,1619,75,'none','#263844',12)
for a,b in [((520,1619),(635,1546)),((635,1546),(695,1641)),((695,1641),(520,1619)),((635,1546),(755,1547)),((755,1547),(695,1641)),((755,1547),(804,1619))]:line(*a,*b,'#d55246',8)
line(292,1705,995,1705,'#377b9d',12)
arrow(520,1505,520,1536)
txt(115,1733,'WALL',18,700);txt(926,1733,'ROOM →',18,700)
txt(300,1755,'Lower the other rear axle, then both front axle ends.',17)

rect(34,1753,1132,216,'#e3eff4',14)
txt(57,1792,'BEFORE LETTING GO',22,700)
txt(57,1826,'① Turn both wheels by hand: no tire, spoke, brake or chain contact.',19)
txt(57,1858,'② Rotate the pedals fully: no wall contact or lift from either stand.',19)
txt(57,1890,'③ Check all fasteners and the real wall clearance.',19)
txt(57,1939,'Illustrative assembly. Printed joints and wall installation have not been load tested.',17,400,'#7c3e30')
txt(42,2025,'3D CLOSE-UP: STAND + WALL ARMS',27,700)
detail=Path(__file__).with_name('11380-wall-stand-assembly-3d.svg').read_text()
detail=detail[detail.index('>')+1:detail.rindex('</svg>')]
add('<svg x="35" y="2048" width="1130" height="735" viewBox="0 0 1130 735">'+detail+'</svg>')
add('</svg>')
Path(__file__).with_name('11380-wall-assembly.svg').write_text('\n'.join(out))
