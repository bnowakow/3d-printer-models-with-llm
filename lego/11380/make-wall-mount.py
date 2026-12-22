"""Two-piece braced wall arms, four assemblies (two per wheel stand). Millimeters."""
import importlib.util
from pathlib import Path
_spec=importlib.util.spec_from_file_location("stand",Path(__file__).parent/"make-stand.py")
_mod=importlib.util.module_from_spec(_spec);_spec.loader.exec_module(_mod)
mesh,stl,project=_mod.mesh,_mod.stl,_mod.project
from pathlib import Path
ROOT=Path(__file__).parent
# Wheel center plane from the wall, estimated from the user's ruler photos.
# Stand base is 156 mm across and has pilot holes 12 mm from each end.
WHEEL_OFFSET=100
STAND_NEAR_HOLE=WHEEL_OFFSET-78+12 # 34 mm
STAND_FAR_HOLE=WHEEL_OFFSET+78-12  # 166 mm
EXTENSION_START=120
EXTENSION_LENGTH=74               # 28 mm beyond the far stand pilot

def bore_x(cells,xs,cy,cz,r):
 for x in xs:
  for y in range(cy-r,cy+r+1):
   for z in range(cz-r,cz+r+1):
    if (y+.5-cy)**2+(z+.5-cz)**2<r*r: cells.discard((x,y,z))
def bore_z(cells,zs,cx,cy,r):
 for z in zs:
  for x in range(cx-r,cx+r+1):
   for y in range(cy-r,cy+r+1):
    if (x+.5-cx)**2+(y+.5-cy)**2<r*r: cells.discard((x,y,z))

def wall():
 c=set()
 # Wall face x=0; four pieces mount two per stand. Upper top surface at z=110.
 for x in range(160):
  for y in range(40):
   for z in range(110):
    flange=x<12
    top=z>=100 and x<120 or z>=100 and z<105 and x>=120
    # Widen the diagonal into the full-width shelf with a sloped shoulder.
    # Its far end reaches the shelf underside instead of ending in a thin tip.
    half_width=min(20,8+max(0,z-68)*0.45)
    web=(abs(y+.5-20)<half_width and x<140 and z>=max(0,int(8+0.66*x)) and z<100)
    if flange or top or web:c.add((x,y,z))
 for y in (6,34):
  for z in (25,75):bore_x(c,range(12),y,z,3) # wall screw pilot, enlarge for chosen fixing
 # Drill through the diagonal web too. A shallow bore into the shelf leaves
 # the near stand fastener blind, and the first lap hole can hit the web.
 for x in (STAND_NEAR_HOLE,132,145,155):bore_z(c,range(110),x,20,2)
 return mesh(c)
def extension():
 c=set()
 # At installation, translate x by 120 and z by 60; overlap x=120..160.
 for x in range(EXTENSION_LENGTH):
  for y in range(40):
   for z in range(50):
    top=(z>=45 if x<40 else z>=40)
    half_width=min(20,8+max(0,z-18)*0.6)
    web=(x>=40 and abs(y+.5-20)<half_width and z>=max(0,int(40-0.34*(x-40))) and z<40)
    if top or web:c.add((x,y,z))
 for x in (12,25,35,STAND_FAR_HOLE-EXTENSION_START):bore_z(c,range(50),x,20,2)
 return mesh(c)
if __name__=='__main__':
 for kind,fn in [('wall-arm',wall),('wall-arm-extension',extension)]:
  v,t=fn();name='11380-'+kind
  stl(ROOT/(name+'.stl'),v,t);project(ROOT/(name+'.3mf'),name,v,t)
  print(name,len(v),len(t))
