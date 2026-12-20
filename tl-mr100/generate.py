"""Run with Python 3 from this repository. Dimensions in mm."""
import json, struct, zipfile
from pathlib import Path
from itertools import product
from collections import Counter
from math import prod

root = Path(__file__).resolve().parent
length, antenna, depth, height = 190, 26, 128, 40
wall, gap, skin = 1.35, .4, 1.32
W = length + 2*wall
D = depth + antenna + 3*wall
split = wall + antenna
assert W+2*(gap+wall)<248 and length>160

def boxes(lid):
    margin = gap+wall if lid else 0
    x,y = W+2*margin,D+2*margin
    z = skin+(9 if lid else height)
    # Continuous rim. Solid skin over antennas, open grid over router.
    yield (0,0,0,x,split+wall+margin,skin)
    yield (0,y-5,0,x,y,skin)
    for a in (0,x-wall):
        yield (a,0,0,a+wall,y,z)
    for b in (0,y-wall):
        yield (0,b,0,x,b+wall,z)
    for a in (0,x-5):
        yield (a,0,0,a+5,y,skin)
    for i in range(1,9):
        a = x*i/9
        yield (a-1.6,0,0,a+1.6,y,skin)
    for i in range(1,6):
        b = split+wall+margin+depth*i/6
        yield (0,b-1.6,0,x,b+1.6,skin)
    if not lid:
        yield (0,split,0,x,split+wall,z)
        # Short side stops leave room to lift the router out.
        for b in (split+wall+depth/6,split+wall+5*depth/6):
            yield (wall+158,b-1,0,x,b+1,skin+24)

def mesh(parts):
    # Boolean union via a grid cut at all box boundaries.
    axes = [sorted({round(p[j],5) for p in parts for j in (i,i+3)}) for i in range(3)]
    cells=set()
    for p in parts:
        inds=[axes[i%3].index(round(v,5)) for i,v in enumerate(p)]
        cells.update(product(*(range(inds[i],inds[i+3]) for i in range(3))))
    pts,faces={},[]
    volume=0
    for cell in sorted(cells):
        volume+=prod(a[k+1]-a[k] for a,k in zip(axes,cell))
        for i,s in product(range(3),(-1,1)):
            n=list(cell)
            n[i]+=s
            if tuple(n) in cells: continue
            q=[]
            for u,v in [(0,0),(1,0),(1,1),(0,1)]:
                k=list(cell)
                k[i]+=int(s>0)
                k[(i+1)%3]+=u
                k[(i+2)%3]+=v
                pt=tuple(a[j] for a,j in zip(axes,k))
                q.append(pts.setdefault(pt,len(pts)))
            if s<0: q.reverse()
            faces.extend([(q[0],q[1],q[2]),(q[0],q[2],q[3])])
    edges=Counter((f[i-1],f[i]) for f in faces for i in range(3))
    assert all(c==1 and edges[b,a]==1 for (a,b),c in edges.items())
    print('PLA grams',round(volume*.00124,1),'triangles',len(faces))
    return list(pts),faces,[(a[0]+a[-1])/2 for a in axes]

def project(filename, layout, profile, mini=False):
    objects=items=config=''
    for i,(name,parts,x,y) in enumerate(layout,1):
        pts,faces,center=mesh(list(parts))
        with (root/(name+'.stl')).open('wb') as out:
            out.write(struct.pack('<80sI',b'TL-MR100',len(faces)))
            for face in faces:
                out.write(struct.pack('<12fH',0,0,0,*(v for j in face for v in pts[j]),0))
        vertices=''.join('<vertex x="%g" y="%g" z="%g"/>'%tuple(round(a-b,5) for a,b in zip(p,center)) for p in pts)
        triangles=''.join('<triangle v1="%d" v2="%d" v3="%d"/>'%f for f in faces)
        objects+=f'<object id="{i}" type="model" name="{name}"><mesh><vertices>{vertices}</vertices><triangles>{triangles}</triangles></mesh></object>'
        items+=f'<item objectid="{i}" transform="1 0 0 0 1 0 0 0 1 {x} {y} {center[2]}"/>'
        config+=f'<object id="{i}"><metadata key="name" value="{name}"/><metadata key="extruder" value="1"/><part id="{i}" subtype="normal_part"><metadata key="name" value="{name}"/></part></object>'
    for i,(name,*_) in enumerate(layout[:1] if mini else layout,1):
        ids = range(1,len(layout)+1) if mini else [i]
        instances = ''.join(f'<model_instance><metadata key="object_id" value="{j}"/><metadata key="instance_id" value="0"/><metadata key="identify_id" value="{j}"/></model_instance>' for j in ids)
        title = 'Split lid' if mini else name
        config+=f'<plate><metadata key="plater_id" value="{i}"/><metadata key="plater_name" value="{title}"/>{instances}</plate>'
    with zipfile.ZipFile(root/filename,'w',zipfile.ZIP_DEFLATED) as out:
        out.writestr('[Content_Types].xml','<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/><Default Extension="config" ContentType="application/octet-stream"/></Types>')
        out.writestr('_rels/.rels','<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>')
        out.writestr('3D/3dmodel.model',f'<model unit="millimeter" xml:lang="en-US" xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" xmlns:BambuStudio="http://schemas.bambulab.com/package/2021"><metadata name="Application">BambuStudio-02.09.02.65</metadata><metadata name="BambuStudio:3mfVersion">1</metadata><resources>{objects}</resources><build>{items}</build></model>')
        out.writestr('Metadata/model_settings.config','<config>'+config+'</config>')
        out.writestr('Metadata/project_settings.config',json.dumps(profile,indent=2))

def mini_profile():
    base = Path('/Applications/BambuStudio.app/Contents/Resources/profiles/BBL')
    def resolve(kind,name):
        data=json.loads((base/kind/(name+'.json')).read_text())
        result=resolve(kind,data['inherits']) if 'inherits' in data else {}
        for template in data.get('include',[]):
            result.update(resolve(kind,template))
        result.update({k:v for k,v in data.items() if k not in
                       'name type inherits include from setting_id instantiation description compatible_printers'.split()})
        return result
    machine='Bambu Lab A1 mini 0.4 nozzle'
    process='0.28mm Extra Draft @BBL A1M'
    filament='Bambu PLA Basic @BBL A1M'
    settings=resolve('machine',machine)
    settings.update(resolve('process',process))
    settings.update(resolve('filament',filament))
    settings.update(printer_settings_id=machine,print_settings_id=process,
                    filament_settings_id=[filament],filament_colour=['#367998'],
                    enable_support='0',brim_type='no_brim',wall_loops='2',
                    curr_bed_type='Textured PEI Plate')
    return settings

def mini_layout():
    # Coordinates in assembly space before centering each part on the bed.
    x,y=W+2*(gap+wall),D+2*(gap+wall)
    cap=61
    span=154
    assert y<=170 and 0<x-2*cap<span-50
    for right in (False,True):
        start,end=(x-cap,x) if right else (0,cap)
        parts=[(max(a,start),b,c,min(d,end),e,f) for a,b,c,d,e,f in boxes(True)
               if a<end and d>start]
        edge=start if right else end-4
        parts.append((edge,0,0,edge+4,y,skin))
        yield ('mini-right' if right else 'mini-left',parts,101 if right else 37,90)
    # Both rails face down in use. The thicker center fills the opening
    # between caps, with 0.5 mm free at each end. Lip goes outside tray.
    for name,width,pos in [('antenna',33,151),('rear',9,175)]:
        inset=(span-(x-2*cap))/2+.5
        parts=[(0,0,0,width,span,1.88),
               (0,inset,0,width,span-inset,1.88+skin),
               (0,inset,0,wall,span-inset,1.88+skin+9)]
        yield ('mini-'+name,parts,pos,90)

if __name__=='__main__':
    with zipfile.ZipFile(root.parent/'command-clothes-hooks/command-hooks-A1.3mf') as src:
        profile=json.loads(src.read('Metadata/project_settings.config'))
    profile.update(layer_height='0.28',initial_layer_print_height='0.2',wall_loops='2',enable_support='0',brim_type='no_brim',sparse_infill_density='0%',top_shell_layers='3',bottom_shell_layers='3')
    project('TL-MR100-A1.3mf',[('tray',boxes(False),128,128),('lid',boxes(True),435.2,128)],profile)
    project('TL-MR100-lid-A1-mini.3mf',list(mini_layout()),mini_profile(),True)
