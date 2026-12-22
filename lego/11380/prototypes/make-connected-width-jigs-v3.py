"""Lightweight connected axle-width fit jigs for LEGO 11380."""
from pathlib import Path
from collections import Counter
from math import sqrt
from struct import pack
from zipfile import ZipFile, ZIP_DEFLATED

OUT=Path(__file__).parent
SPECS=(('front',74,92),('rear',96,114))
HEIGHT=142
SEAT_BOTTOM=130 # axle center about 134; tire bottom ~13.5 mm
NOTCH=8
FACES=(((-1,0,0),((0,0,0),(0,0,1),(0,1,1),(0,1,0))),
((1,0,0),((1,0,0),(1,1,0),(1,1,1),(1,0,1))),
((0,-1,0),((0,0,0),(1,0,0),(1,0,1),(0,0,1))),
((0,1,0),((0,1,0),(0,1,1),(1,1,1),(1,1,0))),
((0,0,-1),((0,0,0),(0,1,0),(1,1,0),(1,0,0))),
((0,0,1),((0,0,1),(1,0,1),(1,1,1),(0,1,1))))

def make(name,spacing,width):
    centers=(width//2-spacing//2,width//2+spacing//2)
    cells=set()
    for z in range(HEIGHT):
        if z<5:
            # Slim bridge, plus two 34-mm-long feet for balance.
            for x in range(-18,width+18):
                for y in range(8,18):cells.add((x,y,z))
            for cx in centers:
                for x in range(cx-4,cx+4):
                    for y in range(0,40):cells.add((x,y,z))
        else:
            # Shaft 8 x 10 mm; flares into a 28-mm-deep saddle over 20 mm.
            half_depth=5+min(9,max(0,(z-105)//2))
            for side,cx in zip((-1,1),centers):
                # Outside diagonal brace stops the two stays splaying apart.
                if z<115:
                    brace_x=round(cx+side*18*(115-z)/115)
                    for bx in range(brace_x-2,brace_x+3):
                        for by in range(8,18):cells.add((bx,by,z))
                for x in range(cx-4,cx+4):
                    for y in range(13-half_depth,13+half_depth):
                        if name=='rear' and side==1:
                            # Through-hole on the drive/chain side; opposite seat remains open.
                            if (y+0.5-13)**2+(z+0.5-135)**2 < 4.5**2: continue
                        elif z>=SEAT_BOTTOM and 9<=y<17: continue
                        cells.add((x,y,z))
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
    assert all(v==2 for v in edges.values())
    return vertices,triangles

def stl(path,vertices,triangles):
    with path.open('wb') as f:
        f.write(b'LEGO 11380 connected width jig'.ljust(80,b'\0'));f.write(pack('<I',len(triangles)))
        for a,b,c in triangles:
            p,q,r=(vertices[i] for i in (a,b,c))
            u=[q[i]-p[i] for i in range(3)];v=[r[i]-p[i] for i in range(3)]
            n=(u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0]);mag=sqrt(sum(t*t for t in n))
            f.write(pack('<12fH',*(t/mag for t in n),*p,*q,*r,0))

def project(path,objects):
    parts=[];build=[]
    for i,(name,vertices,triangles) in enumerate(objects,1):
        vv=''.join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x,y,z in vertices)
        tt=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in triangles)
        parts.append(f'<object id="{i}" name="11380-{name}-connected-jig" type="model"><mesh><vertices>{vv}</vertices><triangles>{tt}</triangles></mesh></object>')
        build.append(f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 0 {(i-1)*47} 0"/>')
    xml='<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+''.join(parts)+'</resources><build>'+''.join(build)+'</build></model>'
    with ZipFile(path,'w',ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rel0" Target="/3D/3dmodel.model" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',xml)

if __name__=='__main__':
    objects=[]
    for name,spacing,width in SPECS:
        v,t=make(name,spacing,width)
        stl(OUT/f'11380-{name}-connected-width-jig-v3.stl',v,t)
        objects.append((name,v,t))
        print(name,spacing,'mm seat spacing',len(t),'triangles')
    project(OUT/'11380-connected-width-jigs-v3.3mf',objects)
