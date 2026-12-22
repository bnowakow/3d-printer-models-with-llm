"""LEGO 11380: braced front/rear stands and four rail halves, millimeters."""
from collections import Counter
from math import sqrt
from pathlib import Path
from struct import pack
from zipfile import ZipFile, ZIP_DEFLATED

ROOT=Path(__file__).parent
WIDTH=156
DEPTH=80
AXLE_Y=40
AXLE_Z=136
SEAT_BOTTOM=132
BASE=8
FRONT_SPACING=73
REAR_SPACING=93
RAIL_LENGTH=175
RAIL_WIDTH=16
RAIL_THICKNESS=8
DRILL_RADIUS=1.6 # pilot ~3.2 mm, drill to suit selected M4 fasteners
FACES=(((-1,0,0),((0,0,0),(0,0,1),(0,1,1),(0,1,0))),
((1,0,0),((1,0,0),(1,1,0),(1,1,1),(1,0,1))),
((0,-1,0),((0,0,0),(1,0,0),(1,0,1),(0,0,1))),
((0,1,0),((0,1,0),(0,1,1),(1,1,1),(1,1,0))),
((0,0,-1),((0,0,0),(0,1,0),(1,1,0),(1,0,0))),
((0,0,1),((0,0,1),(1,0,1),(1,1,1),(0,1,1))))


def mesh(cells):
    vertices=[];lookup={};triangles=[]
    def vertex(p):
        if p not in lookup:lookup[p]=len(vertices);vertices.append(p)
        return lookup[p]
    for x,y,z in cells:
        for (dx,dy,dz),corners in FACES:
            if (x+dx,y+dy,z+dz) in cells:continue
            a,b,c,d=(vertex((x+i,y+j,z+k)) for i,j,k in corners)
            triangles.extend(((a,b,c),(a,c,d)))
    edges=Counter((min(a,b),max(a,b)) for f in triangles for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])))
    assert all(n==2 for n in edges.values()),'Non-manifold edge'
    return vertices,triangles


def stand(kind):
    spacing=FRONT_SPACING if kind=='front' else REAR_SPACING
    centers=((WIDTH-spacing)/2,(WIDTH+spacing)/2)
    cells=set()
    top=144 if kind=='front' else 146
    for z in range(top):
        if z<BASE:
            for x in range(WIDTH):
                for y in range(DEPTH):
                    # The center bridge is shared by front and rear. It splits
                    # the long unsupported opening into two shorter windows
                    # and ties the fore/aft edges together below the tire.
                    if x<16 or x>=WIDTH-16 or y<14 or y>=DEPTH-14 or abs(x+.5-WIDTH/2)<4 or any(abs(x+.5-c)<14 for c in centers):
                        cells.add((x,y,z))
        else:
            for side,cx in zip((-1,1),centers):
                # Strong upright with larger contact head.
                half_y=12 if z>=115 else 10
                for x in range(WIDTH):
                    if abs(x+.5-cx)>6:continue
                    for y in range(AXLE_Y-half_y,AXLE_Y+half_y):
                        if kind=='rear' and side==1:
                            # Drive-side closed oval, 9 mm fore-aft by 12 mm vertical.
                            if ((y+.5-AXLE_Y)/4.5)**2+((z+.5-AXLE_Z)/6)**2<1:continue
                        elif z>=SEAT_BOTTOM and AXLE_Y-4<=y<AXLE_Y+4:continue
                        cells.add((x,y,z))
                if z<=123:
                    # Outer lateral diagonal brace carries the pedal side load to the foot.
                    bx=cx+side*25*(123-z)/123
                    for x in range(WIDTH):
                        if abs(x+.5-bx)<4:
                            for y in range(AXLE_Y-7,AXLE_Y+7):cells.add((x,y,z))
                    # Fore-aft braces on both sides resist rocking while cranking.
                    for end in (-1,1):
                        by=AXLE_Y+end*27*(123-z)/123
                        for y in range(DEPTH):
                            if abs(y+.5-by)<4:
                                for x in range(WIDTH):
                                    if abs(x+.5-cx)<5:cells.add((x,y,z))
    # A brace's projected foot can land in a base opening, especially on the
    # narrower front spacing. Fill that gap with a tapered, continuous gusset
    # for BOTH stands. At z=8 it reaches the upright/base rib; by z=28 it
    # merges into the diagonal brace without a sudden unsupported end.
    for z in range(29):
        reach=max(0.0,min(1.0,(28-z)/20))
        for side,cx in zip((-1,1),centers):
            bx=cx+side*25*(123-z)/123
            inner=bx+(cx-bx)*reach
            lo,hi=sorted((inner,bx))
            for x in range(max(0,int(lo)-4),min(WIDTH,int(hi)+5)):
                if lo-3<=x+.5<=hi+3:
                    for y in range(AXLE_Y-7,AXLE_Y+7):cells.add((x,y,z))
    # Four pilot locations in each base. Use rear-forward / front-backward row for rails.
    for x in (12,WIDTH-12):
        for y in (10,DEPTH-10):
            for z in range(BASE):
                for i in range(-2,3):
                    for j in range(-2,3):
                        if (i+.5)**2+(j+.5)**2<DRILL_RADIUS**2:
                            cells.discard((x+i,y+j,z))
    return mesh(cells)


def rail(kind):
    cells=set()
    for x in range(RAIL_WIDTH):
        for y in range(RAIL_LENGTH):
            for z in range(RAIL_THICKNESS):
                # Identical installed Z plane; complementary 30 mm half-laps.
                if kind=='rear' and y>=145 and z>=4: continue
                if kind=='front' and y<30 and z<4: continue
                cells.add((x,y,z))
    for y in (10,20,155,165):
        for z in range(RAIL_THICKNESS):
            for x in range(RAIL_WIDTH):
                for j in range(-2,3):
                    if (x+.5-RAIL_WIDTH/2)**2+(j+.5)**2<DRILL_RADIUS**2:
                        cells.discard((x,y+j,z))
    return mesh(cells)


def stl(path,vertices,triangles):
    with path.open('wb') as f:
        f.write(b'LEGO 11380 full stand'.ljust(80,b'\0'));f.write(pack('<I',len(triangles)))
        for a,b,c in triangles:
            p,q,r=(vertices[i] for i in (a,b,c))
            u=[q[i]-p[i] for i in range(3)];v=[r[i]-p[i] for i in range(3)]
            n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);mag=sqrt(sum(t*t for t in n))
            f.write(pack('<12fH',*(t/mag for t in n),*p,*q,*r,0))


def project(path,name,vertices,triangles):
    vv=''.join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x,y,z in vertices)
    tt=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in triangles)
    xml='<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources><object id="1" name="'+name+'" type="model"><mesh><vertices>'+vv+'</vertices><triangles>'+tt+'</triangles></mesh></object></resources><build><item objectid="1"/></build></model>'
    with ZipFile(path,'w',ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rel0" Target="/3D/3dmodel.model" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',xml)

if __name__=='__main__':
    for kind in ('front','rear','rail-rear','rail-front'):
        v,t=rail(kind.split('-')[1]) if kind.startswith('rail-') else stand(kind)
        name=f'11380-{kind}-stand' if not kind.startswith('rail-') else f'11380-connector-{kind}-half'
        stl(ROOT/f'{name}.stl',v,t)
        project(ROOT/f'{name}.3mf',name,v,t)
        print(name,len(v),'vertices',len(t),'triangles',round(len(t)/2),'surface quads')
