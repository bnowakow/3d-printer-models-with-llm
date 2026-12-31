# LEGO 76460 travel case

A tray with one fitted bay per build, and a push-on lid. The set travels assembled. Nothing here has been printed or tried on the real set yet.

![Case with the set packed and the lid behind it, and the empty tray with its outer size](76460-travel-case-preview.png)

![Top view of the tray with bay sizes and stud positions](76460-travel-case-dimensions.svg)

## Print

1. Print the [stud fit test](../stud-fit-test/README.md) first.
2. Open the project for your printer.

**A1 mini:** [76460-travel-case-A1-mini.3mf](76460-travel-case-A1-mini.3mf). It is set up for the Bambu Lab A1 mini with a 0.4 mm nozzle, 0.2 mm layers, 3 walls, 15% infill, PLA and no supports.

- **Plate 1** has the tray: about 3 h 29 min and 162 g.
- **Plate 2** has the lid: about 1 h 30 min and 65 g.

**A1:** [76460-travel-case-A1.3mf](76460-travel-case-A1.3mf). It is set up for the Bambu Lab A1 with a 0.4 mm nozzle, 0.2 mm layers, 3 walls, 15% infill, PLA and no supports. The tray is on plate 1 (about 3 h 33 min, 162 g) and the lid on plate 2 (about 1 h 31 min, 65 g). Side by side they are about 2 mm too wide for the A1's bed.

STL files: [tray](76460-travel-case-tray.stl) · [lid](76460-travel-case-lid.stl). The lid is 176.6 mm wide on the A1 mini's 180 mm bed, so both projects have the brim off.

## Pack

- **Lying on their backs:** wheel tower with the wheel up, hourglasses with the clock wheels to the left, and the four figures.
- **Standing:** table on four studs, stool in its sockets, cat on two studs.
- The open bay at the front right is for wands and spare parts. Put them in a small bag, because they can slip under the lid.

The tallest builds stop 1.5 to 2 mm below the lid. Eight small ribs on the tray grip the lid with 0.15 mm of planned interference. If it is too tight, sand the ribs; if it is loose, raise `RIB` in [make-case.py](make-case.py) and reprint the tray. The lid has no latch, so use a rubber band in a bag.
