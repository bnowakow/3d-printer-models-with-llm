# LEGO 11206 motorcycle stand

First revision for Spidey on his Motorcycle vs. Rhino (11206-1). Keep set-specific deliverables in this directory.

![LEGO 11206 stand on its own and with both tires in their pockets](11206-motorcycle-stand-preview.png)

![Top view and lengthwise section with the stand, pocket and axle dimensions](11206-motorcycle-stand-dimensions.svg)

## Fit evidence

- [LEGO instructions page](https://www.lego.com/en-pl/service/building-instructions/11206). The [official PDF](https://www.lego.com/cdn/product-assets/product.bi.core.pdf/6619512.pdf) is also saved as a [local copy](sources/lego-11206-building-instructions.pdf).
- Pages 26–39 show the frame and wheels going together. Page 39 shows both axles on the same line, separated by eight standard 8 mm pitches as inferred from the drawing. The working wheelbase is **64 mm**, pending physical measurement. The two blue 70682 frame halves capture both wheels on a common centerline.
- [BrickLink inventory](https://www.bricklink.com/catalogItemInv.asp?S=11206-1&bt=0&sortAsc=A&sortBy=0&v=0) lists two 58090 tires at **30.4 mm OD × 14 mm wide**, on 55981 rims. The parameterized inventory URL was indexed when the [original BrickLink URL](https://www.bricklink.com/catalogItemInv.asp?S=11206-1) displayed a JavaScript verification page.
- Pages 55, 63 and 68 show the hinged red claws, finished body and rear web assembly. Keep raised supports near the wheels and leave space beside the middle of the chassis. Check claw clearance with the claws in the intended pose.

## Design and printing

- [OpenSCAD source](11206-motorcycle-stand.scad) is the master. [STL](11206-motorcycle-stand.stl) is the print file. The [preview](11206-motorcycle-stand-preview.png) shows the stand and nominal tire placement.
- One-piece **108 × 50 × 10 mm** plinth with a narrower waist, two curved wheel pockets and flared entries. The pockets are **15.2 mm** wide at their narrowest, **17.6 mm** at the entry and **6.4 mm** deep. The seat floor is **3.6 mm** above the bed.
- The STL was checked as a closed, consistently wound single solid with a flat bottom. Digital clearance checks used nominal tire cylinders with ±0.7 mm longitudinal offset and ±0.5 mm transverse offset at 0.015 mm above the seat. The physical motorcycle and a printed stand have yet to be fit-tested.
- Bambu Studio 2.9.2.62 sliced the STL using the A1 mini 0.4 mm nozzle, Bambu PLA Basic, 0.20 mm Standard, and supports disabled. The result had 50 layers and no support toolpaths. Estimated use was 16 g and 25 minutes on that profile. Import at 100% with the bottom flat on the plate and select your own printer preset.
- To revise the fit, measure tire OD, tire width and axle center-to-center distance with the wheels straight. Set `tire_diameter`, `tire_width` and `wheelbase` in OpenSCAD. Adjust `side_clearance` for side play or `seat_flat_length` for fore-aft play. Use F5 with `show_tires` enabled to preview nominal tire placement. Use F6 and File → Export → Export as STL for the printable solid.

A [Bambu Studio project](11206-motorcycle-stand.3mf) is also present. It was saved separately from the CLI slice described above.
