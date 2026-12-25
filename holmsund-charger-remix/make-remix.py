"""Experimental modular remix of Frugalize's Thingiverse 6963558 STL.

Millimetres. Keep the original charger shell; remove most of its one fin at
x=102, cap the cut, and add five external slide sockets. No mesh reconstruction
of the charger's opening is performed. Socket shells overlap the original mesh
and are united by the slicer. Change the fin reach without changing the core.
"""
from collections import Counter, defaultdict
from pathlib import Path
from struct import unpack_from
import importlib.util

ROOT = Path(__file__).parent
spec = importlib.util.spec_from_file_location('mesh_helper', ROOT.parent / 'lego/11380/make-stand.py')
helper = importlib.util.module_from_spec(spec)
spec.loader.exec_module(helper)
CUT = 102.0
WALL_REACH = 60  # photo suggests ~40 mm gap; includes 20 mm adjustment buffer
DOWN_REACH = 78  # similar to original 80 mm fin


def clipped_source():
    raw = (ROOT / 'source/Macbook_Charger_Case_Wedge.stl').read_bytes()
    count = unpack_from('<I', raw, 80)[0]
    vertices, triangles, lookup = [], [], {}

    def vertex(p):
        key = tuple(round(v, 5) for v in p)
        if key not in lookup:
            lookup[key] = len(vertices)
            vertices.append(key)
        return lookup[key]

    for i in range(count):
        p = [unpack_from('<fff', raw, 84 + 50*i + 12*j) for j in (1, 2, 3)]
        out = []
        for a, b in zip(p, p[1:] + p[:1]):
            if a[0] >= CUT: out.append(a)
            if (a[0] < CUT <= b[0]) or (b[0] < CUT <= a[0]):
                t = (CUT-a[0])/(b[0]-a[0])
                out.append((CUT, a[1]+t*(b[1]-a[1]), a[2]+t*(b[2]-a[2])))
        if len(out) >= 3:
            ids = [vertex(v) for v in out]
            for j in range(1, len(ids)-1):
                if len({ids[0], ids[j], ids[j+1]}) == 3:
                    triangles.append((ids[0], ids[j], ids[j+1]))

    # All unpaired edges on the planar cut form the boundary of the removed fin.
    edges = Counter(tuple(sorted((a,b))) for tri in triangles for a,b in
                    ((tri[0],tri[1]),(tri[1],tri[2]),(tri[2],tri[0])))
    boundary = [(a,b) for (a,b),n in edges.items()
                if n == 1 and vertices[a][0] == CUT and vertices[b][0] == CUT]
    adjacency = defaultdict(list)
    for a,b in boundary:
        adjacency[a].append(b); adjacency[b].append(a)
    assert boundary and all(len(v)==2 for v in adjacency.values()), 'Cut boundary is not a closed loop'
    unused = {tuple(sorted(e)) for e in boundary}
    while unused:
        start, nxt = next(iter(unused)); loop = [start, nxt]
        unused.remove(tuple(sorted((start,nxt))))
        while True:
            options = [v for v in adjacency[loop[-1]] if v != loop[-2]]
            nxt = options[0]
            if nxt == start: break
            edge = tuple(sorted((loop[-1],nxt)))
            assert edge in unused, 'Cut loop did not close'
            unused.remove(edge);loop.append(nxt)
        unused.discard(tuple(sorted((loop[-1],start))))
        # This cut passes only through the original 8 mm thick fin, a convex
        # section. A centroid fan retains all source edge vertices exactly.
        center = vertex((CUT, sum(vertices[v][1] for v in loop)/len(loop),
                         sum(vertices[v][2] for v in loop)/len(loop)))
        for a,b in zip(loop,loop[1:]+loop[:1]):
            # outward normal on the removed x side
            cross = (vertices[a][1]-vertices[center][1])*(vertices[b][2]-vertices[center][2])-(vertices[a][2]-vertices[center][2])*(vertices[b][1]-vertices[center][1])
            triangles.append((center,b,a) if cross > 0 else (center,a,b))
    return vertices, triangles


def socket_mesh():
    cells = set()
    # Keep every socket off the charger insertion path and both narrow ends.
    # The original floor is solid near x=145..195 at z=0..1, but has
    # openings just above it. Sleeves overlap the permanent floor by only
    # 1 mm and stop at z=1; they cannot bridge those original openings.
    # Four narrow sockets fit in the permanent floor span x=145..195.
    # Their ends stop at x=194, well before the sacrificial round antiwarp
    # tab near x=205..214. The roof socket is over the solid roof.
    for x0 in (142,155,168,181):
        for x in range(x0,x0+13):
            for y in range(82,108):
                for z in range(-17,2):
                    tunnel = (y < 94 and x0+2 <= x < x0+11
                              and -13 <= z < -6)
                    if not tunnel: cells.add((x,y,z))
        for y in (85,90):
            for z in range(-11,-8):
                cells.add((x0+3,y,z));cells.add((x0+10,y,z))
    x0=160
    for x in range(x0,x0+13):
        for y in range(82,108):
            for z in range(81,101):
                tunnel = (y < 94 and x0+2 <= x < x0+11 and 86 <= z < 93)
                if not tunnel: cells.add((x,y,z))
    return helper.mesh(cells)


def downward_fin(reach=DOWN_REACH):
    cells = set()
    # The blade hangs from the first underside sleeve. The plug slides from
    # the wall side; nothing projects into the charger's end opening.
    for x in range(144,153):
        for y in range(82,94):
            for z in range(-13,-6): cells.add((x,y,z))
    for x in range(145,152):
        for y in range(94,103):
            for z in range(-reach,-6): cells.add((x,y,z))
    return helper.mesh(cells)


def wall_fin(reach=WALL_REACH):
    cells = set()
    # Plug into the underside rear-facing socket, below the original floor.
    for x in range(170,179):
        for y in range(94-reach,94):
            for z in range(-13,-6):cells.add((x,y,z))
    return helper.mesh(cells)


def side_brace(side, wall_reach=WALL_REACH):
    """Wall contact in an underside socket, clear of the charger opening."""
    cells = set()
    x0 = 157 if side == 'left' else 183
    for x in range(x0,x0+9):
        for y in range(94-wall_reach,94):
            for z in range(-13,-6): cells.add((x,y,z))
    return helper.mesh(cells)


def write(name, result):
    v,t = result
    helper.stl(ROOT / f'{name}.stl',v,t)
    print(name,len(v),len(t))


def combine(parts):
    vertices, triangles = [], []
    for v,t in parts:
        offset = len(vertices)
        vertices.extend(v)
        triangles.extend(tuple(i+offset for i in tri) for tri in t)
    return vertices, triangles


if __name__ == '__main__':
    source, sockets = clipped_source(), socket_mesh()
    write('charger-core-source-trimmed',source)
    write('charger-core-sockets',sockets)
    write('charger-core-with-sockets',combine((source,sockets)))
    write('down-fin-78mm-upper',downward_fin())
    write('wall-fin-60mm',wall_fin())
    write('side-brace-left-60mm',side_brace('left'))
    write('side-brace-right-60mm',side_brace('right'))
