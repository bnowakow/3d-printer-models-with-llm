# LEGO 11380 wall mount: preliminary load review

**Revision note (100 mm layout):** The current compact arm layout places the wheel center plane approximately 100 mm from the wall. The calculations below describe the **earlier 198 mm layout** and are retained as a more demanding gravity-bending comparison; their lap point-load model does not describe the new two-bolt support path. At 1 kg, a 100 mm wall offset would give roughly **0.98 N·m** of total gravity moment, before hand forces. A 20 N disturbance applied 100 mm from the wall would contribute up to **2.0 N·m**, depending on its direction and where it is reacted. No new safe working load is established. The [physical test](#physical-test-for-the-100-mm-layout) below has been updated for the current layout.

This is a hand calculation from the generated geometry, **not a physical load test or a finite-element validation**. It does not certify the mount. The filament, print direction and bonding, bolt preload, actual wall, anchors, installed dimensions and bicycle mass have not been established.

## Geometry inspected

- Four arms carry two 156 × 80 mm stands. Each arm has a 12 mm deep wall flange, a 40 mm wide shelf and a 40 mm long extension lap.
- At the lap, the wall-arm shelf and extension are each approximately **5 mm thick**, together approximately 10 mm. There are **three** aligned Ø4 mm nominal printed pilot positions per lap, at x = 132, 145 and 155 mm from the wall. The M4 clearance drilling and washers change the local section.
- Each wall flange has four Ø6 mm through holes, two at z = 25 mm and two at z = 75 mm: **50 mm** between lower and upper rows.
- In the earlier layout, the nominal wheel axle line was approximately **198 mm from the wall** (it is now 100 mm). The first stand attachment is at approximately x = 132 mm; actual load transfer through the upright and base is more complicated than a single point load.

## Static example, assuming a 5 kg model

The 5 kg case below was an intentionally heavy comparison, **not an estimate of the LEGO bicycle's mass**. Gravity force is 5 × 9.81 = **49 N**. With the assumed 198 mm reach, the total wall moment is approximately **9.7 N·m**. If all four arms share load equally, each sees approximately **12.3 N vertical** and **2.43 N·m** at the wall. At x = 120 mm, the approximate per-arm moment from a point load at x = 198 mm is **0.96 N·m**.

For a 40 × 5 mm rectangular shelf, the section modulus about its thin direction is 40 × 5² / 6 = **167 mm³**. A *single* 5 mm layer carrying the entire 0.96 N·m lap moment would therefore see **5.7 MPa nominal bending stress**, before hole concentrations, layer adhesion, peel, bolt bearing, creep and uneven load sharing. This is a deliberately simplified beam result. It cannot be compared to generic filament tensile strength as a pass criterion. A perfectly bonded two-layer, 10 mm section would have four times the section modulus, but the bolted printed lap is not a perfectly bonded beam.

The 50 mm wall-hole row separation would require a total approximate tension/compression couple of **9.7 / 0.05 = 194 N**. With ideal sharing, that is about **24 N tension per upper wall fixing** across eight upper holes. Real anchor forces can be much higher because of unequal contact, leverage at the flange, imperfect wall flatness and installation tolerances. The wall also takes downward shear and any pedaling side load.

| Assumed load | Total wall moment | Per-arm lap moment at x = 120 mm* | Nominal stress in one 40 × 5 mm layer* |
| --- | ---: | ---: | ---: |
| 1 kg static | 1.94 N·m | 0.19 N·m | 1.15 MPa |
| 5 kg static | 9.7 N·m | 0.96 N·m | 5.7 MPa |
| 5 kg at 3× static load | 29.1 N·m | 2.87 N·m | 17.2 MPa |
| 10 kg static | 19.4 N·m | 1.91 N·m | 11.5 MPa |

\* Equal sharing between four arms, point load at 198 mm, one 5 mm lap layer taking the moment. These are comparison scenarios, not measured loads or safety factors.

## Pedaling is a different load case

If the bicycle weighs under 1 kg, gravity is under **9.81 N** total. A person pressing a pedal with just **10 N** (roughly the force of a 1 kg weight) can already exceed that total static force. A firmer **20 N** push is twice the bike's approximate weight. The force can act briefly on one side, lift an open saddle or rock a stand; dividing it equally among all four arms would conceal that local case. The drivetrain torque itself depends on crank length and hand force; chain tension and wheel acceleration depend on gearing and friction. We have not measured any of these during pedaling.

For scale, if a **20 N vertical** disturbance were carried by **only one arm** at the 198 mm axle line, its wall moment would be **3.96 N·m** and its moment at the start of the lap (x = 120 mm) **1.56 N·m**. In the simplified one-layer beam model this is **9.4 MPa nominal bending stress** at the lap, before concentrations or print-direction effects. This is a deliberately pessimistic force path, not a prediction of the actual reaction. Reversing the force can also put the joint in peel and lift a wheel out of an open seat, which the bending number does not assess.

## Findings

The calculation **does not establish a safe working load**. The critical unknowns are the drilled 5 mm lap sections, layer adhesion and creep, local bolt bearing and possible prying, stand-to-arm connections, open-seat retention under uplift, and the wall anchors. The long-term load and repeated pedal input make a one-time static check insufficient. The previous assembly instructions counted two lap bolts per arm despite three aligned pilot positions; they now specify all three, for **24 M4 bolts** in the assembly.

## Physical test for the 100 mm layout

### Why the weight cannot simply move from 198 mm to 100 mm

Positions are distances from the wall face, checked against `make-wall-mount.py`, `make-stand.py` and the exported STLs.

| Feature | Position |
| --- | ---: |
| Stand base | 22–178 mm |
| Near stand hole | 34 mm |
| **Wheel center plane** | **100 mm** |
| Arm/extension lap | 120–160 mm |
| Lap bolts | 132, 145, 155 mm |
| Far stand hole | 166 mm |
| Extension tip | 194 mm |

The wheel center plane is on the wall side of the lap. A weight hung directly from the bare arm at 100 mm puts **no bending moment on the lap or extension**, so it would miss the joint most in need of testing. In the real mount, the stand base bridges the arm between the holes at 34 and 166 mm. A centered load divides about equally between those holes if the base is much stiffer than the arm. The test therefore uses two load positions:

- **A, normal load path:** a stiff bar resting on spacers at 34 and 166 mm, loaded at **100 mm**.
- **B, far-hole load:** the weight hung directly from the hole at **166 mm**. This is deliberately harsher and covers the load tipping outward, away from the wall.

| Test, one arm | Moment at wall | Moment at lap start (x = 120 mm) | Nominal stress, one 40 × 5 mm layer |
| --- | ---: | ---: | ---: |
| Bare arm, 3 kg at 100 mm (*not used*) | 2.94 N·m | 0 | 0 |
| A: 3 kg at 100 mm on the bar | 2.94 N·m | 0.68 N·m | 4.1 MPa |
| B: 3 kg at 166 mm | 4.89 N·m | 1.35 N·m | 8.1 MPa |
| C: 1 kg at 166 mm, arm inverted | 1.63 N·m | 0.45 N·m | 2.7 MPa |

The stress column uses the same simplified one-layer model as above, without hole concentrations or layer-adhesion effects. The 3 kg maximum is a chosen test load: a 1 kg bike plus a 20 N (about 2 kg) push, all on one arm. It is **not a rated capacity**. Weigh the bike with the printed stands and rails; if they exceed 1 kg together, raise the maximum to that mass plus 2 kg.

### Method

1. Print one arm and one extension with the filament and settings intended for the final mount. Plate 3 of the current project holds one pair. Drill the three lap holes for M4 and bolt them with washers and locknuts: M4×25 at 132 mm, M4×20 at 145 and 155 mm.
2. Screw the flange through all four holes to a rigid board or bench, with the arm horizontal. Keep people and feet clear, and put padding under a weight hung only a few centimeters above the floor.
3. Measure the height of the extension tip, unloaded.
4. **Test A.** Lay a stiff bar along the shelf on two equal spacers centered at 34 and 166 mm. It must not touch the arm between them. Lay a short crosspiece over the bar at 100 mm and hang the weight from both of its ends, clear of the arm. Load 0.5, 1, 2, then 3 kg, holding each for 10 minutes. Include the bar, crosspiece and container in the weight.
5. **Test B.** Remove the bar. Hang the weight from an M4 bolt through the 166 mm hole, with a large washer on top. Repeat the same four steps, then leave 2 kg on for 24 hours to look for creep.
6. **Test C, uplift.** Refix the arm upside down and hang 0.5, then 1 kg from the 166 mm hole, for 10 minutes each. This reverses the load on the lap.
7. At each step record the tip height and inspect the lap, holes, web and flange. After unloading, wait 10 minutes and measure the tip again.

**Stop and treat the arm as failed** if there is cracking, whitening, layer separation, a gap opening at the lap, a loosened bolt, or sagging that continues during a 10-minute hold. As a working limit, also fail it if the tip stays more than 1 mm from its starting height after unloading.

Record the filament, print settings, load, duration, tip deflection and fixture in the results table in the [current guide](../README.md#load-test-results). Test the other three arms the same way before use. Then test the assembled mount on its actual wall with the bicycle supported independently, turning the wheels and pedaling gently. A successful arm test does not certify the wall fixings, the stand-to-arm bolts, or long-term creep resistance.
