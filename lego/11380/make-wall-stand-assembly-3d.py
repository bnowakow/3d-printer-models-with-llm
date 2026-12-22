"""Self-contained exploded 3D-style closeup of one stand and its two arms."""
from pathlib import Path
from xml.sax.saxutils import escape

p=[]
def s(v):p.append(v)
def t(x,y,v,size=20,color='#18324a',weight=400):s(f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}">{escape(v)}</text>')
def line(a,b,c='#536d80',w=3,dash=''):
 s(f'<line x1="{a[0]}" y1="{a[1]}" x2="{b[0]}" y2="{b[1]}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" {f"stroke-dasharray={dash!r}" if dash else ""}/>')
def poly(pts,fill,stroke='#305369',w=2):s(f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a,b in pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linejoin="round"/>')
def circ(x,y,r,fill,stroke='none',w=1):s(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>')
def scene(ox,oy,lift):
 def q(x,y,z):return (ox+1.65*x+0.98*y,oy+0.42*x-0.8*y-1.6*z)
 def face(pts,fill):poly([q(*v) for v in pts],fill)
 # Two complete arms are along opposite y edges of the 80 mm stand base.
 for yy in (10,70):
  face([(0,yy-20,-110),(12,yy-20,-110),(12,yy-20,0),(0,yy-20,0)],'#54768a')
  face([(12,yy-19,-12),(120,yy-19,-12),(160,yy-19,-7),(194,yy-19,-7),(194,yy+19,-7),(12,yy+19,-12)],'#b6c8d0')
  face([(12,yy-17,-12),(12,yy-17,-80),(140,yy-17,-12)],'#91b3c1')
  face([(160,yy-17,-8),(175,yy-17,-29),(194,yy-17,-8)],'#91b3c1')
  for xx in (34,166):
   a=q(xx,yy,-7);circ(*a,4,'#1d3c51')
 # Integral stand base: translucent enough to show four arm pilot locations.
 zz=lift
 face([(22,0,zz),(178,0,zz),(178,80,zz),(22,80,zz)],'#8fd2db')
 face([(22,0,zz),(178,0,zz),(178,0,zz+8),(22,0,zz+8)],'#3992a7')
 face([(178,0,zz),(178,80,zz),(178,80,zz+8),(178,0,zz+8)],'#2e798f')
 # Two uprights and their side braces are ONE print with the base.
 for xx in (63,137):
  face([(xx-6,29,zz+8),(xx+6,29,zz+8),(xx+6,29,zz+84),(xx-6,29,zz+84)],'#277b97')
  face([(xx-6,29,zz+8),(xx+6,29,zz+84),(xx+6,51,zz+84),(xx-6,51,zz+8)],'#5caac1')
  face([(xx-22,31,zz+8),(xx-7,31,zz+8),(xx-5,31,zz+72)],'#69acc1')
  face([(xx+22,49,zz+8),(xx+7,49,zz+8),(xx+5,49,zz+72)],'#69acc1')
 for xx in (34,166):
  for yy in (10,70):
   a=q(xx,yy,zz+8);circ(*a,5,'#fff','#1b526c',2)
   if lift:
    b=q(xx,yy,0);line((a[0],a[1]+6),(b[0],b[1]-7),'#db7644',3,'6 5')
 # The stand's y direction is the front-to-rear bike direction.
 if lift:
  t(ox+20,oy-272,'ONE PRINTED STAND',19,'#156b85',700)
  t(ox+20,oy-247,'base + two uprights',17)
  t(ox+32,oy+90,'TWO JOINED WALL ARMS',19,'#38596b',700)
 else:
  t(ox+9,oy-180,'STAND BASE RESTS ON ARMS',19,'#156b85',700)

s('<svg xmlns="http://www.w3.org/2000/svg" width="1130" height="735" viewBox="0 0 1130 735">')
s('<rect width="1130" height="735" fill="#f7fafb"/>')
t(28,38,'HOW THE WHEEL STAND MEETS THE WALL ARMS',27,weight=700)
t(28,65,'The flat base is already part of each wheel stand. Nothing inserts into the uprights.',18,color='#526879')
s('<rect x="22" y="87" width="535" height="576" rx="13" fill="white" stroke="#d5e0e8"/>')
s('<rect x="573" y="87" width="535" height="576" rx="13" fill="white" stroke="#d5e0e8"/>')
t(42,121,'1  ALIGN (exploded)',22,weight=700)
t(593,121,'2  LOWER + BOLT (assembled)',22,weight=700)
scene(66,575,51)
scene(618,515,0)
t(43,636,'Four holes: x = 12/144 mm, y = 10/70 mm on stand base.',16)
t(593,636,'Use four M4 bolts, washers and locknuts per stand.',16)
s('<rect x="22" y="680" width="1086" height="43" rx="8" fill="#e2eef3"/>')
t(40,708,'Repeat for FRONT and REAR. Both stands use the same arm-to-base connection.',17,weight=700)
s('</svg>')
Path(__file__).with_name('11380-wall-stand-assembly-3d.svg').write_text('\n'.join(p))
