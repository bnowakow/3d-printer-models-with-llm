# LEGO 11380 compact wall mount — current model

Open [11380-wall-mount-A1-mini.3mf](11380-wall-mount-A1-mini.3mf) for the complete **six-plate Bambu A1 mini project**. Plate 1 contains the front and rear wheel stands; plate 2 contains four rail halves; plates 3–6 each contain one wall arm and one extension. The four arm pairs are interchangeable. The project keeps the user's Auto Orient layout, 6 wall loops and 35% gyroid infill. Bambu Studio sliced all six plates after the four arm/extension holes were changed to through holes.

The wheel center plane is designed to sit about **100 mm from the wall**, estimated from ruler photos. The 156 mm stand bases start about 22 mm from the wall. The bike, handlebar and pedals must be checked against the actual wall before drilling. The front and rear stands differ in axle spacing; the rear crank-side seat is a closed oval. The stand base and its uprights are a single print.

![Assembled wall mount: four wall arms, front and rear wheel stands, and two connecting rails](../../images/lego-11380-wall-mount.png)

## Current files

| Part | Quantity | STL | Individual 3MF |
| --- | ---: | --- | --- |
| Front wheel stand | 1 | [front stand](11380-front-stand.stl) | [front stand](11380-front-stand.3mf) |
| Rear wheel stand | 1 | [rear stand](11380-rear-stand.stl) | [rear stand](11380-rear-stand.3mf) |
| Front rail half | 2 | [front rail](11380-connector-rail-front-half.stl) | [front rail](11380-connector-rail-front-half.3mf) |
| Rear rail half | 2 | [rear rail](11380-connector-rail-rear-half.stl) | [rear rail](11380-connector-rail-rear-half.3mf) |
| Wall arm | 4 | [wall arm](11380-wall-arm.stl) | [wall arm](11380-wall-arm.3mf) |
| Short arm extension | 4 | [extension](11380-wall-arm-extension.stl) | [extension](11380-wall-arm-extension.3mf) |

## Assembly

The flat base and axle uprights are one printed wheel stand. The two wall arms sit **beneath** that base:

![Exploded and assembled 3D views of one wheel stand on two wall arms](11380-wall-stand-assembly-3d.svg)

[Open the stand-to-arm diagram full size](11380-wall-stand-assembly-3d.svg).

![Five-step assembly sheet with a 3D close-up of the wheel stand on its wall arms](11380-wall-assembly.svg)

![Arm hole map: bolt positions joining each pair of wall arms to a stand base](11380-arm-to-stand-holes.svg)

![Rail hole map: bolt positions joining the rails to the rear and front stand bases](11380-rail-to-stand-holes.svg)

1. Make four identical arm pairs. Overlap each arm and extension by 40 mm; align and bolt their **three** lap holes.
2. Put two arm pairs **under** each wheel stand base, one at each edge of its 80 mm depth. Align the two stand attachment holes in each pair with the four base pilots. The rear closed oval faces the room/crank side.
3. Position the stands 360 mm axle-center to axle-center. Put a rear and front rail half along each outer edge. The rear rail attaches at the rear stand's forward row (local y=70 mm); the front rail attaches at the front stand's rearward row (local y=10 mm). Their 30 mm half-laps meet between the stands.
4. At each rail end, bolt through **rail → stand base → arm**. At the other four stand corners, bolt through **stand base → arm**. Bolt each rail half-lap at both of its aligned holes. Use washers and locknuts, not threads cut into printed plastic.
5. Hold the frame level against the wall, mark the four holes in each flange (16 wall fixings total), and use anchors chosen for the actual wall. Support the bike independently during the first fit, wheel-turn and full pedal-turn checks.

### Which holes to use

**Arm pairs under each stand:** Orange holes fasten the stand base to the arms. The rails share one row at each stand.

![Top-view hole map for wall arms beneath front and rear wheel stand bases](11380-arm-to-stand-holes.svg)

**Rails from rear to front:** Orange holes share the stand/arm bolts; dark holes fasten the two rail half-laps.

![Top-view hole map for the rails and their half-laps](11380-rail-to-stand-holes.svg)

**Complete picture-led sequence:**

![Five-step wall mount assembly guide](11380-wall-assembly.svg)

### Bolt lengths after the through-hole change

These are estimated under-head M4 bolt lengths with ordinary washers on both sides, a locknut, and visible thread beyond the nut. Check your actual washers and nuts against a printed part. **The near-wall stand hole passes through about 80 mm of diagonal web**; the earlier M4×30/35 shopping list is obsolete.

| Joint | Count | Approximate printed stack | Suggested bolt |
| --- | ---: | ---: | --- |
| Outer two arm/extension lap holes | 8 | 10 mm | M4×20 |
| Lap hole closest to wall, through short web | 4 | 15 mm | M4×25 |
| Rail half-laps | 4 | 8 mm | M4×20 |
| Stand + far extension, no rail | 2 | 21 mm | M4×35 |
| Rail + stand + far extension | 2 | 29 mm | M4×40 |
| Stand + near wall arm through web, no rail | 2 | 88 mm | M4×100 |
| Rail + stand + near wall arm through web | 2 | 96 mm | M4×110 |

Totals: **12× M4×20, 4× M4×25, 2× M4×35, 2× M4×40, 2× M4×100, 2× M4×110**. Printed pilots need drilling to suit the through bolts. The wall flange is 12 mm thick and has 6 mm through holes; wall screw length and anchor type depend on the wall material.

The arm joint and wall fixings have not been physically load tested. Do not rely on the model until the assembled mount is tested on its actual wall, including repeated pedal movement and checking for uplift at either axle seat.

## Regeneration

Run [make-stand.py](make-stand.py), [make-wall-mount.py](make-wall-mount.py), then [make-a1-mini-project.py](make-a1-mini-project.py). The latter uses [source/auto-oriented-layout.3mf](source/auto-oriented-layout.3mf) as its plate layout template. The current diagrams come from [make-hole-maps.py](make-hole-maps.py), [make-wall-assembly.py](make-wall-assembly.py) and [make-wall-stand-assembly-3d.py](make-wall-stand-assembly-3d.py). Historical print trials, old drawings and previous notes are in [prototypes](prototypes/).
