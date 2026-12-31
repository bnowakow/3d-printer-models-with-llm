"""Pictures (three.js in headless Chrome) and dimension drawings (SVG)."""
import base64, html, json, os, subprocess, tempfile, urllib.request
from pathlib import Path
import numpy as np
import set76460 as K
from ldraw import CACHE

HERE = Path(__file__).resolve().parent
CHROME = os.environ.get('CHROME', '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome')
THREE_URL = 'https://unpkg.com/three@0.160.1/build/three.min.js'


def pack(tris, color): return {'c': color, 'p': base64.b64encode(np.asarray(tris, '<f4').tobytes()).decode()}


def pack_solid(m, color):
    g = m.to_mesh()
    return pack(np.asarray(g.vert_properties)[:, :3][np.asarray(g.tri_verts)], color)


def render(path, title, subtitle, views):
    cache = CACHE / 'three-0.160.1.min.js'
    if not cache.exists(): cache.write_bytes(urllib.request.urlopen(THREE_URL).read())
    data = {'title': title, 'sub': subtitle, 'views': [
        {**{k: v for k, v in w.items() if k not in ('solids', 'lego')},
         'solids': [pack_solid(*q) for q in w['solids']], 'lego': [pack(*q) for q in w.get('lego', [])]} for w in views]}
    page = (HERE / 'viewer.html').read_text().replace('/*THREE*/', cache.read_text()).replace('/*DATA*/', 'const DATA=' + json.dumps(data))
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        f = Path(t) / 'v.html'; f.write_text(page)
        subprocess.run([CHROME, '--headless=new', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--hide-scrollbars',
                        f'--user-data-dir={t}/profile', '--window-size=1600,900', '--virtual-time-budget=15000',
                        f'--screenshot={path}', f.as_uri()], check=True, stderr=subprocess.DEVNULL, timeout=240)


class Plan:
    """Top view in millimeters with y up, then an optional side view below it."""
    S = 5  # pixels per mm

    def __init__(self, title, w, d, top=0):
        self.w, self.d, self.title, self.body, self.extra, self.bottom = w, d, title, [], '', 26

    def xy(self, x, y): return (x + self.w/2 + 26) * self.S, (self.d - y + 20) * self.S

    def poly(self, contours, fill, stroke='#4b505a', width=1.5, dx=0, dy=0):
        d = ''.join('M' + 'L'.join('%.1f %.1f' % self.xy(x+dx, y+dy) for x, y in c) + 'Z' for c in contours)
        self.body.append(f'<path d="{d}" fill="{fill}" fill-rule="evenodd" stroke="{stroke}" stroke-width="{width}"/>')

    def outline(self, solid, heights, at, base=None):
        shades = [base or '#dfe1e6', '#cfd2d9', '#bfc3cc'] if not base else [base, '#f4ecd6']
        for z, fill in zip(heights, shades):
            self.poly(solid.slice(z).to_polygons(), fill, dx=at[0], dy=at[1])

    def seat(self, name, x, y, rz):
        kind = K.seat_kind(name)
        if kind in ('tower', 'hourglass', 'table'):
            self.poly(K.footprint(kind).rotate(rz).to_polygons(), '#ffffff', '#8a3b12', 1.5, x, y)
        a = np.radians(rz)
        for u, v in K.STOOL_LEGS if kind == 'stool' else K.STUDS[kind]:
            px, py = self.xy(x + u*np.cos(a) - v*np.sin(a), y + u*np.sin(a) + v*np.cos(a))
            r, fill = (K.SOCKET_D/2, '#3b3f48') if kind == 'stool' else (K.STUD_D/2, '#f0b81c')
            self.body.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r*self.S:.1f}" fill="{fill}" stroke="#4b505a"/>')

    def text(self, x, y, s, anchor='middle', size=17):
        px, py = self.xy(x, y)
        self.body.append(f'<text x="{px:.1f}" y="{py+6:.1f}" text-anchor="{anchor}" font-size="{size}" paint-order="stroke" stroke="#fff" stroke-width="4">{html.escape(s)}</text>')

    def dim(self, a, b, s, way='h'):
        (x0, y0), (x1, y1) = self.xy(*a), self.xy(*b)
        t = [(-5, 0, 5, 0), (0, -5, 0, 5)][way == 'h']
        self.body.append(f'<path d="M{x0:.1f} {y0:.1f}L{x1:.1f} {y1:.1f}' + ''.join(f'M{x+t[0]:.1f} {y+t[1]:.1f}L{x+t[2]:.1f} {y+t[3]:.1f}' for x, y in ((x0, y0), (x1, y1))) + '" stroke="#8a3b12" stroke-width="1.5" fill="none"/>')
        cx, cy = (x0+x1)/2, (y0+y1)/2
        self.body.append(f'<text x="{cx:.1f}" y="{cy+6:.1f}" text-anchor="middle" font-size="18" font-weight="600" fill="#8a3b12" stroke="#fff" stroke-width="7" paint-order="stroke">{html.escape(s)}</text>')

    def note(self, s): self.text(-self.w/2, -17, s, 'start'); self.bottom = 28

    def profile(self, pts, heights, title):
        k = -20 - max(z for _, z in pts) - 14
        self.text(-self.w/2, -20, title, 'start')
        self.poly([[(y-self.w/2, z+k) for y, z in pts]], '#cfd2d9')
        for y, z, s in heights: self.dim((y-self.w/2, k), (y-self.w/2, z+k), s, 'v')
        self.bottom = -k + 8

    def section(self, solid, strips, x, title, dims):
        """Cut through solids at x; y becomes the distance from the wall."""
        k = -24 - 172 - 8
        self.text(-self.w/2, -26, title, 'start')
        turn = lambda m: m.translate([-x, 0, 0]).rotate([0, -90, 0]).slice(0).to_polygons()
        for m, fill in [(solid, '#cfd2d9')] + [(t, '#e2c98a') for t in strips]:
            self.poly([[(-y - 60, abs(zz) + k) for zz, y in c] for c in turn(m)], fill)
        for a, b, _, s in dims: self.dim((-68 if s == '172' else -20, a+k), (-68 if s == '172' else -20, b+k), s, 'v')
        self.dim((-60, k-6), (-10, k-6), '50')
        self.bottom = -k + 14

    def save(self, path):
        w, h = (self.w+52)*self.S, (self.d+20+self.bottom)*self.S
        legend = (f'<g font-size="16"><circle cx="{w-430}" cy="34" r="9" fill="#f0b81c" stroke="#4b505a"/><text x="{w-415}" y="40">stud Ø{K.STUD_D}</text>'
                  f'<circle cx="{w-305}" cy="34" r="8" fill="#3b3f48"/><text x="{w-290}" y="40">socket Ø{K.SOCKET_D}</text>'
                  f'<rect x="{w-165}" y="25" width="20" height="18" fill="#fff" stroke="#8a3b12"/><text x="{w-138}" y="40">{K.RECESS} mm indent</text></g>')
        path.write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h:.0f}" font-family="Helvetica, Arial, sans-serif" fill="#22242a">'
                        f'<title>{html.escape(self.title)}</title><rect width="100%" height="100%" fill="#fff"/><text x="20" y="40" font-size="22" font-weight="700">{html.escape(self.title)}</text>'
                        f'{legend}<g transform="translate(0 30)">{"".join(self.body)}</g></svg>\n')
