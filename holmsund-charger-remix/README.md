# HOLMSUND charger holder remix

This project **modifies Frugalize's [Sofa/Bed Apple Macbook Charger Wedge case](https://www.thingiverse.com/thing:6963558)** (Thingiverse 6963558). The original STL, author notes, and license are retained in [`source/`](source/). The remix is shared under **CC BY-SA 4.0**, with credit to Frugalize.

![Original charger case and single wedge by Frugalize](images/source-preview.png)

## Fit and assembly

The photo suggests about **40 mm** between sofa and wall and about **150–160 mm** across the padded top at the pictured position. The removable wall fin and two side braces reach **60 mm** toward the wall, giving roughly **20 mm extra adjustment**. They are experimental: measure the actual gap where the holder will sit, and test that the sofa can move without forcing the charger against the wall. The wall is a stabilizing contact, not a clamp.

The source wedge is trimmed at x=102 mm and capped, leaving the original charger shell. The core adds **five interchangeable slide sockets**: four below the permanent floor and one over the solid roof. All five open toward the wall. The underside sleeves stop at z=1 mm, below the original floor openings. Their x=142–194 mm span ends before the original round break-off tab near x=205–214 mm; no sleeve depends on a removable tab. Both narrow ends and the charger's slide-in opening are clear. There is **no socket on the people-facing side**. The plugs use the same nominal 9 mm × 7 mm tongue and slide in without glue. Print a longer fin or a different brace without reprinting the core. PETG is recommended for repeated insertion, but the supplied A1 mini project currently uses a PLA Basic profile; choose your actual filament and reslice before printing.

![Dimensioned assembly concept showing side, roof and underside sockets, clear charger entry, wall fin and downward fin](images/layout.svg)

Slide the **78 mm downward fin** into the first underside socket. The left brace, central wall fin and right brace use the next three underside sockets, respectively; their separated wall contacts help resist rotation. The roof socket is an optional position for future accessories. If a tongue needs excessive force, stop and tune the fit in the generator or lightly deburr it. Do not glue the parts. Keep the cable clear of upholstery. The original source includes break-off print tabs to reduce warping; remove those after printing.

## Print files

![Dimensioned A1 mini plate layout with core and downward fin on plate 1, three wall contacts on plate 2](images/plates.svg)

Open [holmsund-charger-A1-mini.3mf](holmsund-charger-A1-mini.3mf). Its **two A1 mini plates** contain one each of the five parts below: plate 1 has the core and downward fin; plate 2 has the wall fin and both side braces. The 0.4 mm nozzle, 0.28 mm Extra Draft PLA Basic profile and tree supports are saved. Inspect the sliced preview before printing. Change the filament profile if printing PETG and reslice.

| Part | Purpose |
| --- | --- |
| [charger-core-with-sockets.stl](charger-core-with-sockets.stl) | Trimmed original charger shell plus five socket sleeves |
| [down-fin-78mm-upper.stl](down-fin-78mm-upper.stl) | Removable downward fin, first underside socket |
| [wall-fin-60mm.stl](wall-fin-60mm.stl) | Central wall contact, third underside socket |
| [side-brace-left-60mm.stl](side-brace-left-60mm.stl) | Left anti-rotation contact, second underside socket |
| [side-brace-right-60mm.stl](side-brace-right-60mm.stl) | Right anti-rotation contact, fourth underside socket |

The source trim and socket-only STLs are intermediate meshes. The socket sleeves intentionally overlap the original shell for slicer union. To change only a detachable part, edit `DOWN_REACH` or `WALL_REACH` in [make-remix.py](make-remix.py) and regenerate the STLs; retain the existing core. The two side braces currently share `WALL_REACH`. These are untested physical fit dimensions; a short test print of a socket and tongue is prudent before the full plate.
