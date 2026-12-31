"""Read LDraw parts (library.ldraw.org, CC BY 4.0) as triangles in millimeters, z up.

Used only for fit checks and pictures. Files are cached outside the repository.
"""
import functools, os, subprocess, time
from pathlib import Path
import numpy as np

CACHE = Path(os.environ.get('LDRAW_CACHE', Path.home() / '.cache/ldraw-parts'))
CACHE.mkdir(parents=True, exist_ok=True)


def fetch(name):
    name = name.lower().replace('\\', '/')
    file = CACHE / name.replace('/', '__')
    if file.exists():
        return file.read_text(errors='ignore')
    for attempt in range(3):  # the server throttles bursts with 404-like replies
        for base in ('official/parts', 'official/p', 'unofficial/parts', 'unofficial/p'):
            url = f'https://library.ldraw.org/library/{base}/{name}'
            reply = subprocess.run(['curl', '-sL', '-m', '30', '-w', '\n%{http_code}', url],
                                   capture_output=True, text=True, errors='ignore').stdout
            body, code = reply.rsplit('\n', 1)
            if code == '200' and body.lstrip().startswith('0'):
                file.write_text(body)
                return body
        time.sleep(1 + attempt)
    raise FileNotFoundError(f'LDraw part {name}')


@functools.lru_cache(None)
def raw(name):
    groups = {}
    for line in fetch(name).splitlines():
        t = line.split()
        if not t:
            continue
        if t[0] == '1' and len(t) >= 15:
            v = np.array(t[2:14], float)
            for color, tris in raw(' '.join(t[14:])):
                groups.setdefault(t[1] if color == '16' else color, []).append(tris @ v[3:].reshape(3, 3).T + v[:3])
        elif t[0] in '34':
            p = np.array(t[2:2 + 3 * int(t[0])], float).reshape(-1, 3)
            groups.setdefault(t[1], []).append(p[[[0, 1, 2]] + ([[0, 2, 3]] if t[0] == '4' else [])])
    return [(c, np.concatenate(x)) for c, x in groups.items()]


@functools.lru_cache(None)
def part(name):
    """All triangles of a part. The origin is usually the top center, below the studs."""
    t = np.concatenate([x for _, x in raw(name + '.dat')])
    return np.stack([t[..., 0], t[..., 2], -t[..., 1]], -1) * .4
