"""Small top-of-upright contact jigs for LEGO 11380."""
from pathlib import Path
from collections import Counter
from math import sqrt
from struct import pack
from zipfile import ZipFile, ZIP_DEFLATED

OUT=Path(__file__).parent
THICKNESSES=(8,12,16) # along axle; 5 mm v2 gauge already fit
DEPTH=28 # along bicycle
HEIGHT=24
SEAT=8 # previously fit tested on all four axle ends
FLOOR=9 # notch depth 15 mm
FACES=(((-1,0,0),((0,0,0),(0,0,1),(0,1,1),(0,1,0))),
((1,0,0),((1,0,0),(1,1,0),(1,1,1),(1,0,1))),
((0,-1,0),((0,0,0),(1,0,0),(1,0,1),(0,0,1))),
((0,1,0),((0,1,0),(0,1,1),(1,1,1),(1,1,0))),
((0,0,-1),((0,0,0),(0,1,0),(1,1,0),(1,0,0))),
((0,0,1),((0,0,1),(1,0,1),(1,1,1),(0,1,1))))

def make(thickness):
    occupied={(x,y,z) for x in range(thickness) for y in range(DEPTH) for z in range(HEIGHT)
              if not (z>=FLOOR and 10<=y<18)}
    vertices=[];lookup={};triangles=[]
    def v(p):
        if p not in lookup: lookup[p]=len(vertices);vertices.append(p)
        return lookup[p]
    for x,y,z in occupied:
        for (dx,dy,dz),corners in FACES:
            if (x+dx,y+dy,z+dz) in occupied:continue
            a,b,c,d=(v((x+i,y+j,z+k)) for i,j,k in corners)
            triangles.extend(((a,b,c),(a,c,d)))
    edges=Counter((min(a,b),max(a,b)) for f in triangles for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])))
    assert all(n==2 for n in edges.values())
    return vertices,triangles

def stl(path,vertices,triangles):
    with path.open('wb') as f:
        f.write(b'LEGO 11380 small contact jig'.ljust(80,b'\0'));f.write(pack('<I',len(triangles)))
        for a,b,c in triangles:
            p,q,r=(vertices[i] for i in (a,b,c))
            u=[q[i]-p[i] for i in range(3)];v=[r[i]-p[i] for i in range(3)]
            n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);mag=sqrt(sum(t*t for t in n))
            f.write(pack('<12fH',*(t/mag for t in n),*p,*q,*r,0))

def project(path,objects):
    parts=[];build=[]
    for ident,(thickness,vertices,triangles) in enumerate(objects,1):
        vv=''.join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x,y,z in vertices)
        tt=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in triangles)
        parts.append(f'<object id="{ident}" name="11380-contact-{thickness}mm" type="model"><mesh><vertices>{vv}</vertices><triangles>{tt}</triangles></mesh></object>')
        build.append(f'<item objectid="{ident}" transform="1 0 0 0 1 0 0 0 1 {(ident-1)*25} 0 0"/>')
    xml='<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+''.join(parts)+'</resources><build>'+''.join(build)+'</build></model>'
    with ZipFile(path,'w',ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rel0" Target="/3D/3dmodel.model" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',xml)

if __name__=='__main__':
    objects=[]
    for thickness in THICKNESSES:
        vertices,triangles=make(thickness)
        stl(OUT/f'11380-contact-jig-{thickness}mm.stl',vertices,triangles)
        objects.append((thickness,vertices,triangles))
    project(OUT/'11380-small-contact-jigs.3mf',objects)
    print('3 contact jigs: 8/12/16 × 28 × 24 mm')
