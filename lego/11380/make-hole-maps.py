"""Assembly hole maps for the compact 100 mm LEGO 11380 wall mount."""
from pathlib import Path
from xml.sax.saxutils import escape
P=Path(__file__).parent
def svg(title,subtitle,height):
 out=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="{height}" viewBox="0 0 1100 {height}">',
 '<rect width="1100" height="100%" fill="#f4f7f9"/>',
 '<style>text{font-family:Arial,Helvetica,sans-serif;fill:#17334b}</style>',
 f'<text x="38" y="48" font-size="29" font-weight="bold">{escape(title)}</text>',
 f'<text x="38" y="78" font-size="17" fill="#4d6576">{escape(subtitle)}</text>']
 return out
def rect(o,x,y,w,h,fill,stroke='#426078',r=0):o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
def text(o,x,y,v,size=18,color='#17334b',weight='normal'):o.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(v)}</text>')
def circle(o,x,y,color,label=None,r=11):
 o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}" stroke="white" stroke-width="2"/>')
 if label:text(o,x+15,y+6,label,15)
def line(o,x1,y1,x2,y2,color='#46647a',dash=''):
 o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="3" stroke-linecap="round" {f"stroke-dasharray={dash!r}" if dash else ""}/>')

# X is away from wall. Y runs from rear to front of the bicycle. The four
# base pilots are at local x=12/144 and y=10/70, regardless of stand type.
o=svg('A. ARM PAIRS → WHEEL STAND BASES','Top view. Blue bars are the TWO assembled arms UNDER one stand base; orange circles use M4 bolts.',945)
rect(o,36,117,25,605,'#a8b4bc');text(o,36,750,'WALL',18,weight='bold')
def base(y,label,rail_at):
 x=255;w=468;h=240
 for yy in (y+30,y+210):rect(o,110,yy-23,735,46,'#638ea3')
 rect(o,x,y,w,h,'#b7e0e6','#26758b',8)
 # four shared positions, x equivalent to local 12 and 144
 for xx in (x+36,x+w-36):
  for yy in (y+30,y+210):circle(o,xx,yy,'#e4713c')
 text(o,x,y-13,label,20,weight='bold')
 text(o,747,y+40,'arm at base edge y = 10 mm',16)
 text(o,747,y+222,'arm at base edge y = 70 mm',16)
 rail_y=y+210 if rail_at=='bottom' else y+30
 line(o,x+36,rail_y,x+w-36,rail_y,'#7cbbcc','6 6')
 if rail_at=='bottom':text(o,x+95,y+201,'RAILS also on TOP at this row →',17,'#b05822','bold')
 else:text(o,x+95,y+22,'← RAILS also on TOP at this row',17,'#b05822','bold')
base(157,'REAR STAND — frontward row takes rails','bottom')
base(473,'FRONT STAND — rearward row takes rails','top')
rect(o,77,782,943,124,'#e4edf2','none',9)
text(o,100,816,'Each orange hole: 1 M4 bolt through stand base → arm shelf.',19,weight='bold')
text(o,100,846,'At the rail row, that SAME bolt also goes through the rail on top.',18)
text(o,100,876,'Four stand bolts per stand = eight total. Join each arm lap with 3 OTHER bolts first.',18)
o.append('</svg>');(P/'11380-arm-to-stand-holes.svg').write_text('\n'.join(o))

o=svg('B. RAILS → STAND BASES','Top view. The rails run from REAR to FRONT; the dark dots are the rail lap bolts.',1120)
rect(o,39,120,21,802,'#a8b4bc');text(o,35,950,'WALL',17,weight='bold')
sx=230;sw=520
rect(o,sx,165,sw,132,'#b7e0e6','#26758b',7)
rect(o,sx,848,sw,132,'#b7e0e6','#26758b',7)
text(o,780,211,'REAR stand',22,weight='bold');text(o,780,890,'FRONT stand',22,weight='bold')
for x in (sx+40,sx+sw-40):
 # assembled rear and front rail halves; overlap 30 mm at center
 rect(o,x-17,254,34,381,'#5198b9')
 rect(o,x-17,574,34,317,'#3481a4')
 # anchors rear y=70/front y=10, and lap pilot pairs
 circle(o,x,277,'#e4713c')
 circle(o,x,868,'#e4713c')
 for yy in (596,619):circle(o,x,yy,'#344e65',r=8)
line(o,230,1060,750,1060,'#506c80')
text(o,252,1034,'Two sides, same pattern: rail + base + arm at orange holes.',17)
text(o,784,614,'30 mm overlap',17,weight='bold')
text(o,784,643,'2 bolts per side',17)
text(o,784,672,'(4 lap bolts total)',17)
text(o,780,278,'Rail starts at frontward',16)
text(o,780,302,'row of rear base',16)
text(o,780,943,'Rail ends at rearward',16)
text(o,780,967,'row of front base',16)
o.append('</svg>');(P/'11380-rail-to-stand-holes.svg').write_text('\n'.join(o))
