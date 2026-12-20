"""Generate small, flat-bottomed axle-seat fit gauges as STL and 3MF."""
from collections import Counter
from pathlib import Path
from struct import pack
from math import sqrt
from xml.sax.saxutils import escape
from zipfile import ZipFile, ZIP_DEFLATED

OUT = Path(__file__).parent
WIDTHS = (7.0, 8.0, 9.0, 10.0)  # second trial across the axle collar
LENGTH, THICKNESS, HEIGHT = 28.0, 5.0, 14.0


def cross(a, b, c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])


def inside(p, a, b, c):
    return cross(a,b,p) >= -1e-8 and cross(b,c,p) >= -1e-8 and cross(c,a,p) >= -1e-8


def triangulate(poly):
    indices=list(range(len(poly)))
    result=[]
    while len(indices)>3:
        for k in range(len(indices)):
            a,b,c=(indices[(k-1)%len(indices)],indices[k],indices[(k+1)%len(indices)])
            if cross(poly[a],poly[b],poly[c]) <= 1e-8:
                continue
            if any(inside(poly[i],poly[a],poly[b],poly[c]) for i in indices if i not in (a,b,c)):
                continue
            result.append((a,b,c));indices.pop(k);break
        else: raise ValueError('Cannot triangulate profile')
    result.append(tuple(indices))
    return result


def model(opening):
    mid=LENGTH/2
    half=opening/2
    # XZ outline: opening has 0.6 mm lead-in on either side.
    poly=[(0,0),(LENGTH,0),(LENGTH,HEIGHT),(mid+half+2.5,HEIGHT),
          (mid+half,HEIGHT-1.6),(mid+half,4.0),
          (mid-half,4.0),(mid-half,HEIGHT-1.6),
          (mid-half-2.5,HEIGHT),(0,HEIGHT)]
    verts=[(x,y,z) for y in (0,THICKNESS) for x,z in poly]
    n=len(poly);faces=[]
    # XZ CCW points toward -Y; opposite cap reverses winding.
    for a,b,c in triangulate(poly):
        faces.extend(((a,c,b),(a+n,b+n,c+n)))
    for i in range(n):
        j=(i+1)%n
        faces.extend(((i,j,j+n),(i,j+n,i+n)))
    # Orient outward based on signed volume; assert manifold below.
    volume=sum(sum(verts[a][k]*normal(verts[a],verts[b],verts[c])[k] for k in range(3))/6
               for a,b,c in faces)
    if volume < 0: faces=[(a,c,b) for a,b,c in faces]
    edges=Counter((min(a,b),max(a,b)) for f in faces for a,b in ((f[0],f[1]),(f[1],f[2]),(f[2],f[0])))
    assert all(v==2 for v in edges.values())
    assert all(len(set(f))==3 for f in faces)
    return verts,faces


def normal(a,b,c):
    u=[b[i]-a[i] for i in range(3)];v=[c[i]-a[i] for i in range(3)]
    return (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])


def stl(path,verts,faces):
    with path.open('wb') as f:
        f.write(b'LEGO 11380 axle fit gauge'.ljust(80,b'\0'))
        f.write(pack('<I',len(faces)))
        for a,b,c in faces:
            n=normal(verts[a],verts[b],verts[c]);mag=sqrt(sum(v*v for v in n))
            f.write(pack('<12fH',*(v/mag for v in n),*verts[a],*verts[b],*verts[c],0))


def write_3mf(path,objects):
    parts=[];build=[]
    for ident,(opening,verts,faces) in enumerate(objects,1):
        vxml=''.join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x,y,z in verts)
        txml=''.join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a,b,c in faces)
        parts.append(f'<object id="{ident}" name="11380-gauge-{opening:.1f}mm" type="model"><mesh><vertices>{vxml}</vertices><triangles>{txml}</triangles></mesh></object>')
        build.append(f'<item objectid="{ident}" transform="1 0 0 0 1 0 0 0 1 0 {(ident-1)*11} 0"/>')
    model_xml='<?xml version="1.0" encoding="UTF-8"?><model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02"><resources>'+''.join(parts)+'</resources><build>'+''.join(build)+'</build></model>'
    with ZipFile(path,'w',ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml','<?xml version="1.0"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>')
        z.writestr('_rels/.rels','<?xml version="1.0"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        z.writestr('3D/3dmodel.model',model_xml)

if __name__=='__main__':
    objects=[]
    for width in WIDTHS:
        verts,faces=model(width)
        stl(OUT/f'11380-axle-gauge-v2-{width:.1f}mm.stl',verts,faces)
        objects.append((width,verts,faces))
    write_3mf(OUT/'11380-axle-fit-gauges-v2.3mf',objects)
    print('Generated four 28 × 5 × 14 mm v2 gauges and one 3MF plate')
