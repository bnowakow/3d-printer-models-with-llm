"""Dimensioned schematic generated from the same shelf parameters."""
from pathlib import Path
import importlib.util
spec=importlib.util.spec_from_file_location('mounts',Path(__file__).with_name('make-mounts.py'))
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
rows=[]
for i,(key,p) in enumerate(m.VARIANTS.items()):
 x0=35+i*320; scale=1.48; w=p['outer_width']*scale; d=p['outer_depth']*scale
 y0=130
 rows.append(f'''<g transform="translate({x0},0)">
 <text x="0" y="32" class="title">{'Pot only' if i==0 else 'Complete set'}</text>
 <text x="0" y="55">{p['label']}</text>
 <rect x="0" y="{y0}" width="{w}" height="{d}" rx="3" fill="#d9d4c9" stroke="#292521" stroke-width="2"/>
 <rect x="0" y="{y0}" width="{w}" height="{10*scale}" fill="#535d65"/>
 <rect x="{8*scale}" y="{y0+10*scale}" width="{p['inner_width']*scale}" height="{p['inner_depth']*scale}" fill="#f2eee5" stroke="#a8794e" stroke-dasharray="6 4"/>
 <rect x="0" y="{y0+d-7*scale}" width="{w}" height="{7*scale}" fill="#8f5b39"/>
 <rect x="0" y="{y0+10*scale}" width="{8*scale}" height="{(d/scale-17)*scale}" fill="#8f5b39"/>
 <rect x="{w-8*scale}" y="{y0+10*scale}" width="{8*scale}" height="{(d/scale-17)*scale}" fill="#8f5b39"/>
 <text x="{w/2}" y="{y0+d/2}" text-anchor="middle" class="dim">fit area {p['inner_width']} × {p['inner_depth']} mm*</text>
 <text x="{w/2}" y="{y0+d+24}" text-anchor="middle">outer width {p['outer_width']} mm</text>
 <text x="{w/2}" y="{y0+d+44}" text-anchor="middle">wall → front {p['outer_depth']} mm</text>
 <text x="0" y="{y0-13}">WALL / 4 × Ø5.4 mm holes</text>
 </g>''')
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="500" viewBox="0 0 700 500"><style>text{font:15px sans-serif;fill:#282522}.title{font:bold 23px sans-serif}.dim{font:bold 13px sans-serif}</style><rect width="700" height="500" fill="#faf8f3"/>'''+''.join(rows)+'''<text x="35" y="462">* Estimated fit envelope. Measure the actual pot and assembled brown base before mounting.</text><text x="35" y="483">Front and side lips: 5 mm high. Shelf top: 56 mm above the bottom of the wall flange.</text></svg>'''
Path(__file__).with_name('10281-fit-and-wall-mount.svg').write_text(svg)
Path(__file__).parents[2].joinpath('images/lego-10281-wall-shelves.svg').write_text(svg)
