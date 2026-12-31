# LEGO 76460 Hogwarts Castle: Sorting Hat Ceremony

Three printed homes for the set. Each is a separate project in its own folder. Nothing here has been printed or tried on the real set yet.

**Print the [stud fit test](stud-fit-test/README.md) first** (29 min, 11 g). It shows whether your printer's studs grip LEGO before you start a longer print.

Each folder has a sliced project for the **A1 mini** and one for the **A1**.

| Project | Printed size | A1 mini | A1 |
| --- | ---: | --- | --- |
| [Great Hall stage](great-hall-stage/README.md) | 176 × 116 × 31 mm | [1 plate](great-hall-stage/76460-great-hall-stage-A1-mini.3mf), 2 h 31 min, 128 g | [1 plate](great-hall-stage/76460-great-hall-stage-A1.3mf), 2 h 34 min, 128 g |
| [Gothic wall shelf](gothic-wall-shelf/README.md) | 174 × 50 × 172 mm | [2 plates](gothic-wall-shelf/76460-wall-shelf-A1-mini.3mf), 4 h 06 min, 172 g | [1 plate](gothic-wall-shelf/76460-wall-shelf-A1.3mf), 4 h 04 min, 171 g |
| [Travel case](travel-case/README.md) | 177 × 131 × 38 mm closed | [2 plates](travel-case/76460-travel-case-A1-mini.3mf), 4 h 59 min, 227 g | [2 plates](travel-case/76460-travel-case-A1.3mf), 5 h 04 min, 227 g |

![Great Hall stage with the set in place, and the printed part with its studs and indents](great-hall-stage/76460-great-hall-stage-preview.png)

![Gothic wall shelf with the set in place, and its six stud plates sliding in from the front](gothic-wall-shelf/76460-wall-shelf-preview.png)

![Travel case with the set packed, and the empty tray](travel-case/76460-travel-case-preview.png)

## Studs, indents or sockets

| Build | Holds by | Why |
| --- | --- | --- |
| Wheel tower, hourglasses, table | Studs inside a 0.8 mm indent | Studs grip; the indent still locates the build if they print loose |
| Figures | Studs only | You can turn figures or swap their places |
| Cat | Two studs between its paws | The paws are shaped to straddle studs |
| Stool | Four 3.7 mm sockets | It stands on 3.2 mm bars, which cannot take studs |

Each stud sits where the real part has room for it. The wheel tower's base plate has a cutout at the back and rounded corners, so it uses only six positions.

## Where the dimensions come from

- [Official instructions](https://assets.prod.dbix.i.lego.com/pdf/76460/6619355.pdf) for the assembly, and the [Merlin's Bricks inventory](https://www.merlinsbricks.com/sets/lego-76460/) for part numbers.
- [LDraw part files](https://library.ldraw.org/) (CC BY 4.0, by their respective authors) for part shapes. The scripts download them to `~/.cache/ldraw-parts`; they are used for fit checks and pictures, and are not part of the STL files.
- Approximated: the Sorting Hat, two hairpieces and the arm poses use similar LDraw parts. The hourglass roof is stacked from plate heights and may sit a little higher.

Assembled sizes from those parts: tower 48 × 24 mm base, 67.2 mm high, 32 mm deep, with the wheel tiles sweeping 50.6 mm; hourglasses 48 × 16 mm base, 57.6 mm high, clock wheels 10.4 mm past the base; table 48 × 32 × 32 mm.

## Changing the fit

Edit the values at the top of [shared/set76460.py](shared/set76460.py): `STUD_D`, `SOCKET_D`, `RECESS` and `CLEAR`. Then, from this folder, with Python 3.10+ and `numpy` and `manifold3d` installed:

```sh
python3 great-hall-stage/make-stage.py      # STL, fit check, picture and drawing
python3 gothic-wall-shelf/make-shelf.py
python3 travel-case/make-case.py
python3 shared/make-3mf.py                  # Auto Orient, arrange, slice and save the 3MF projects
```

Pictures need Google Chrome; the 3MF step needs Bambu Studio.

## What was checked

- Every stud touches the walls and tubes of the matching LDraw part with 0.00 to 0.05 mm of nominal overlap.
- No LEGO part, taken as its convex hull, enters the print or another build.
- Bambu Studio 2.9.2.65 auto-oriented, arranged and sliced every plate for both printers from the command line. The saved projects were reopened and gave the same result. The layer preview was **not** inspected in the app; the meshes and toolpaths were checked for overhangs instead and contain only short bridges.

The first four ideas are in [proposals](proposals/); their dimensions were early estimates.
