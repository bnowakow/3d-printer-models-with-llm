# LEGO 76460 stud fit test

A small gauge to print before the stage, shelf or case. Nothing here has been printed or tried on the real set yet.

![Gauge with four groups of studs, four groups of sockets and one to four marker dots](76460-stud-fit-test-preview.png)

Open the project for your printer. Both take about 29 minutes and 11 g.

- **A1 mini:** [76460-stud-fit-test-A1-mini.3mf](76460-stud-fit-test-A1-mini.3mf). It is set up for the Bambu Lab A1 mini with a 0.4 mm nozzle, 0.2 mm layers, 3 walls, 15% infill, PLA and no supports.
- **A1:** [76460-stud-fit-test-A1.3mf](76460-stud-fit-test-A1.3mf). It is set up for the Bambu Lab A1 with a 0.4 mm nozzle, 0.2 mm layers, 3 walls, 15% infill, PLA and no supports.

The mesh is also available as an [STL](76460-stud-fit-test.stl).

| Dots | Stud diameter | Stool socket diameter |
| --- | ---: | ---: |
| 1 | 4.7 mm | 3.5 mm |
| 2 | 4.8 mm | 3.6 mm |
| 3 | 4.9 mm (used now) | 3.7 mm (used now) |
| 4 | 5.0 mm | 3.8 mm |

1. Press a 2 × 2 or larger LEGO plate onto each stud group. Pick the smallest size that holds the plate when you turn the gauge upside down and still lets go without a tool.
2. Stand the set's stool in each socket group. Pick the smallest size its legs drop into.
3. If your picks differ from the sizes used now, change `STUD_D` and `SOCKET_D` in [set76460.py](../shared/set76460.py) and [rebuild](../README.md#changing-the-fit).

Use the same filament and settings as the final print. Source: [make-fit-test.py](make-fit-test.py).
