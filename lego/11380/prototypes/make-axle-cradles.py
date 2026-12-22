"""Generate first-fit front/rear axle cradles using integer-mm voxel surfaces."""
from collections import Counter
from pathlib import Path
from struct import pack
from math import sqrt
from zipfile import ZipFile, ZIP_DEFLATED

OUT=Path(__file__).parent
# Axle contact spacing estimated from straight-on photos. Open 8 mm seat was fit tested.
CONFIG=(('front',68,112),('rear',96,140))
DEPTH=62
HEIGHT=144
BASE=8
PILLAR_WIDTH=16
AXLE_Y=31
SEAT_WIDTH=8
SEAT_FLOOR=132 # tire center ~136 -> tire bottom 15.5, 7.5 mm above base


def solid(x,y,z,spacing,width):
    if 0<=x<width and 0<=y<DEPTH and 0<=z<BASE:
        # Open frame: save material and keep the wheel path clear.
        return x<9 or x>=width-9 or y<9 or y>=DEPTH-9 or any(abs(x+0.5-c)<=11 for c in (width//2-spacing//2,width//2+spacing//2))
    for cx in (width//2-spacing//2,width//2+spacing//2):
        dx=abs(x+0.5-cx)
        # fore-aft gusset tapers into the 20-mm-deep vertical shaft.
        extra=max(0,(55-z)//4) if z<55 else 0
        if dx<=PILLAR_WIDTH/2 and abs(y+0.5-AXLE_Y)<=10+extra and BASE<=z<HEIGHT:
            # U groove across pillar's lateral thickness. Open at the top.
            if z>=SEAT_FLOOR and abs(y+0.5-AXLE_Y)<SEAT_WIDTH/2:
                return False
            return True
    return False

# face corners are outward when viewed from outside.
FACES=(((-1,0,0),((0,0,0),(0,0,1),(0,1,1),(0,1,0))),
       ((1,0,0),((1,0,0),(1,1,0),(1,1,1),(1,0,1))),
       ((0,-1,0),((0,0,0),(1,0,0),(1,0,1),(0,0,1))),
       ((0,1,0),((0,1,0),(0,1,1),(1,1,1),(1,1,0))),
       ((0,0,-1),((0,0,0),(0,1,0),(1,1,0),(1,0,0))),
       ((0,0,1),((0,0,1),(1,0,1),(1,1,1),(0,1,1))))


def make(spacing,width):
    # Only boundary cells can emit triangles. Cache the solid for neighbor lookups.
    occupied={(x,y,z) for z in range(HEIGHT) for y in range(DEPTH) for x in range(width)
              if solid(x,y,z,spacing,width)}
    vertices=[];indices={};triangles=[]
    def vertex(pt):
        if pt not in indices: indices[pt]=len(vertices);vertices.append(pt)
        return indices[pt]
    for x,y,z in occupied:
        for (dx,dy,dz),corners in FACES:
            if (x+dx,y+dy,z+dz) in occupied:continue
            v=[vertex((x+a,y+b,z+c)) for a,b,c in corners]
            triangles.extend(((v[0],v[1],v[2]),(v[0],v[2],v[3])))
    # All undirected edges must appear exactly twice, including the open U seats.
    edges=Counter((min(a,b),max(a,b)) for f in triangles for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])))
    assert all(n==2 for n in edges.values())
    assert max(v[2] for v in vertices)==HEIGHT
    return vertices,triangles


def write_stl(path,vertices,triangles):
    with path.open('wb') as f:
        f.write(b'LEGO 11380 axle cradle prototype'.ljust(80,b'\0'))
        f.write(pack('<I',len(triangles)))
        for a,b,c in triangles:
            p,q,r=(vertices[i] for i in (a,b,c))
            u=[q[i]-p[i] for i in range(3)];v=[r[i]-p[i] for i in range(3)]
            n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
            mag=sqrt(sum(t*t for t in n))
            f.write(pack('<12fH',*(t/mag for t in n),*p,*q,*r,0))


def write_3mf(path,objects):
    resources=[];build=[]
    for i,(name,vertices,triangles,y_offset) in enumerate(objects,1):
        vv=''.join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x,y,z in vertices)
        tt=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in triangles)
        resources.append(f'<object id="{i}" name="11380-{name}-axle-cradle" type="model"><mesh><vertices>{vv}</vertices><triangles>{tt}</triangles></mesh></object>')
        build.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 0 {y_offset} 0"/>')
    xml='<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+''.join(resources)+'</resources><build>'+''.join(build)+'</build></model>'
    with ZipFile(path,'w',ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rel0" Target="/3D/3dmodel.model" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',xml)

if __name__=='__main__':
    objects=[]
    for i,(name,spacing,width) in enumerate(CONFIG):
        vertices,triangles=make(spacing,width)
        write_stl(OUT/f'11380-{name}-axle-cradle-v1.stl',vertices,triangles)
        objects.append((name,vertices,triangles,i*70))
        print(name,len(vertices),'vertices',len(triangles),'triangles',width,DEPTH,HEIGHT)
    write_3mf(OUT/'11380-front-rear-axle-cradles-v1.3mf',objects)
