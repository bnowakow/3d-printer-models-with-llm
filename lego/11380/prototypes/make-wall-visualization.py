"""Illustrative axonometric view of the wall mount and LEGO road bike."""
from pathlib import Path
from math import sin,cos,pi
P=Path(__file__).parent/'11380-wall-mounted-bike.svg'
parts=[]
def proj(x,y,z):return (120+1.4*y+0.65*x,695-1.25*z+0.35*x+0.17*y)
def points(coords):return ' '.join(f'{proj(*p)[0]:.1f},{proj(*p)[1]:.1f}' for p in coords)
def poly(coords,fill,stroke='#344256',width=2,opacity=1):parts.append(f'<polygon points="{points(coords)}" fill="{fill}" stroke="{stroke}" stroke-width="{width}" opacity="{opacity}"/>')
def line(a,b,color,width=4,dash=''):
 x1,y1=proj(*a);x2,y2=proj(*b);parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{width}" stroke-linecap="round" {f"stroke-dasharray={dash!r}" if dash else ""}/>')
def circle(p,r,fill,stroke='none',sw=1):
 x,y=proj(*p);parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>')
def label(text,p,dx=0,dy=0,color='#172b46',size=18):
 x,y=proj(*p);parts.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" fill="{color}" font-size="{size}" font-family="Arial,sans-serif">{text}</text>')
parts.append('<svg xmlns="http://www.w3.org/2000/svg" width="1100" height="850" viewBox="0 0 1100 850">')
parts.append('<rect width="1100" height="850" fill="#faf8f3"/>')
parts.append('<text x="30" y="39" font-family="Arial,sans-serif" font-size="27" font-weight="bold" fill="#172b46">LEGO 11380 — bike on the printed wall mount</text>')
parts.append('<text x="30" y="66" font-family="Arial,sans-serif" font-size="16" fill="#465466">Illustrative 3D arrangement. Bike frame and handlebar shape are simplified; check the real wall clearance.</text>')
# Wall plane and four screw plates.
poly([(0,-60,0),(0,510,0),(0,510,440),(0,-60,440)],'#e6e9ed','#9ca7b4',2)
for yy in (10,70,370,430):
 poly([(0,yy-20,0),(0,yy+20,0),(0,yy+20,110),(0,yy-20,110)],'#627c93','#2e4b61',2)
 for oy in (-14,14):
  for zz in (25,75):circle((0,yy+oy,zz),3,'#f4f3ef','#1a364c',1)
# Arm pairs, rear/front.
for yy in (10,70,370,430):
 poly([(12,yy-8,20),(12,yy-8,105),(120,yy-8,105)],'#d79659','#8e5c34',2)
 poly([(120,yy-8,105),(120,yy-8,110),(280,yy-8,110),(280,yy-8,100)],'#f1ba79','#8e5c34',2)
 poly([(160,yy-8,75),(160,yy-8,100),(275,yy-8,100)],'#e9ab6a','#8e5c34',2)
 for xx in (145,155):circle((xx,yy,110),3,'#403d3a')
# Horizontal stand bases and longitudinal rails.
for y0 in (0,360):
 poly([(120,y0,110),(276,y0,110),(276,y0+80,110),(120,y0+80,110)],'#6b9db7','#244a65',3,.9)
for x in (132,264):
 poly([(x-8,70,119),(x+8,70,119),(x+8,370,119),(x-8,370,119)],'#2e729b','#234663',2,.95)
# Wheels, a close approximation of observed 241mm outside diameter.
for yy in (40,400):
 pts=[(198,yy+120.5*cos(2*pi*i/96),246+120.5*sin(2*pi*i/96)) for i in range(97)]
 for a,b in zip(pts,pts[1:]):line(a,b,'#20272d',10)
 for ang in range(0,360,45):line((198,yy,246),(198,yy+95*cos(ang*pi/180),246+95*sin(ang*pi/180)),'#81919a',1.8)
 circle((198,yy,246),11,'#3b454d')
# Uprights and wide braces at both axle positions.
for yy,xs in [(40,(151.5,244.5)),(400,(161.5,234.5))]:
 for xx in xs:
  line((xx,yy,118),(xx,yy,246),'#267ba5',12)
  line((xx,yy,225),(xx,yy-27,118),'#62a3c2',7)
  line((xx,yy,225),(xx,yy+27,118),'#62a3c2',7)
  circle((xx,yy,246),8,'#d9e8ee','#1d5478',2)
# Bike frame in the wheel plane.
rear=(198,40,246);front=(198,400,246);crank=(198,205,252);seat=(198,190,377);head_top=(198,342,360);head_bottom=(198,328,315)
for a,b in [(rear,seat),(seat,crank),(crank,rear),(seat,head_top),(head_bottom,crank),(head_top,head_bottom),(head_bottom,front)]:line(a,b,'#d54d40',12)
line((198,190,377),(198,182,397),'#363e47',6)
line((155,175,399),(240,175,399),'#303844',10)
line((198,342,360),(198,350,380),'#303844',7)
line((85,350,380),(300,350,380),'#303844',9)
# Chainring and drivetrain outside wall.
for i in range(48):
 a=2*pi*i/48;b=2*pi*(i+1)/48
 line((253,205+35*cos(a),252+35*sin(a)),(253,205+35*cos(b),252+35*sin(b)),'#a5a9ac',3)
line((253,205,252),(285,220,210),'#171c24',7)
line((285,220,210),(300,220,210),'#171c24',9)
line((245,40,246),(253,170,235),'#889398',3)
# Labels and pointers.
label('WALL', (0,-44,345),0,0,'#556a7b',22)
label('FRONT', (198,400,385),-17,-8,'#a82724',19)
label('REAR', (198,40,385),-18,-8,'#a82724',19)
label('Crank / chain side → room',(270,245,205),35,-20,'#b13f2e',17)
label('4 braced arms',(20,115,40),0,30,'#8e5c34',18)
label('2 stands + 2 side rails',(180,215,100),-10,70,'#1f648b',17)
parts.append('<rect x="30" y="775" width="1040" height="52" rx="8" fill="#eaf0f3"/>')
parts.append('<text x="47" y="796" font-family="Arial,sans-serif" font-size="16" fill="#25384c">Rear closed oval faces the room. Mount all four wall flanges into suitable anchors.</text>')
parts.append('<text x="47" y="817" font-family="Arial,sans-serif" font-size="15" fill="#526274">Wheelbase 360 mm; axle line about 198 mm out from wall. Verify handlebar and pedal clearance on the real bike.</text>')
parts.append('</svg>')
P.write_text('\n'.join(parts))
print(P)
