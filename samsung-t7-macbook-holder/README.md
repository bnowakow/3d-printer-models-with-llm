# Samsung T7 magnetic holder for a MacBook lid

A low holder that keeps a Samsung T7 on the outside of a 16-inch MacBook Pro lid. Two neodymium magnets are sealed along one long side of the print. They sit over the two spots on the side edge of the lid where magnets hold. The rest of the lid is plain aluminum, and nothing is glued to it.

This project **modifies RedWizard's [Samsung T7 External Drive Case with Cable Holder](https://makerworld.com/en/models/183816-samsung-t7-external-drive-case-with-cable-holder)** (MakerWorld 183816). The original file is kept in [`source/`](source/). The remix is shared under **CC BY-NC-SA 4.0**, the license of the original: credit RedWizard, no commercial use, share alike. See [LICENSE.md](LICENSE.md) for the list of changes.

**Status: prototype.** The dimensions are checked in the model, but the fit and the magnet grip have not been tested in print. Print the test strip first.

![T7 in the holder, with the front of the drive open and the cable cap fitted](images/assembled.png)

| Original case by RedWizard | This remix, apart |
| --- | --- |
| ![Original orange T7 case with a cable strapped to its front](images/source-preview.jpg) | ![Holder, drive and cable cap pulled apart along the slide-in direction](images/exploded.png) |

## Position on the lid

There are two versions. They differ only in which long side holds the magnets, which decides where the cable points:

| Version | Port side (MagSafe) | Other side |
| --- | --- | --- |
| Magnets right: [project](t7-magnetic-holder-A1-mini.3mf) | Cable toward the hinge. **Only the cap keeps the drive from sliding down.** | Cable away from the hinge |
| Magnets left: [project](t7-magnetic-holder-magnets-left-A1-mini.3mf) | Cable away from the hinge. Gravity keeps the drive in. | Cable toward the hinge. **Only the cap keeps the drive from sliding down.** |

Left and right are as seen from the drive side, with the open end down. Where only the cap holds the drive, check that it fits tightly and tape it for the first tests.

![Both versions on the port side of the lid, over two magnet spots 82 mm apart: magnets right with the cable toward the hinge, magnets left with the cable away from it](images/lid-position.svg)

| Magnets right, seen from the lid side | Magnets left, seen from the lid side |
| --- | --- |
| ![See-through view with two magnets along one long edge](images/magnets.png) | ![See-through view with two magnets along the opposite long edge](images/magnets-left.png) |

The spacing was measured from four photos of the lid, scaled to its 355.7 × 248.1 mm size or to the 18 mm magnets. They gave 81–83 mm, and the design uses 82 mm. Both side edges have the two spots, at about the same height. The holder reaches about 2 mm past the side of the lid.

## Version for 25 × 4.5 mm magnets

[t7-magnetic-holder-25mm-A1-mini.3mf](t7-magnetic-holder-25mm-A1-mini.3mf) is a separate project for stronger grip. The rest of this guide describes the 18 × 3 mm version; these points differ:

| | 18 × 3 mm | 25 × 4.5 mm |
| --- | --- | --- |
| Magnet spacing | 82 mm | 96 mm |
| Holder length, height | 102.6 mm, 16.0 mm | 123.7 mm, 17.6 mm |
| Pocket | 18.2 × 3.4 mm | 25.3 × 5.0 mm |
| Pause marker | Layer 19, stops at 3.6 mm | Layer 27, stops at 5.2 mm |

- **Plates:** 1 is the holder with magnets left, 2 the holder with magnets right, 3 the test strip and 4 the same cable cap.
- **Spacing:** these magnets settle farther apart than the 18 mm ones. Two photos gave 97 mm before correcting for the magnets' height, so the design uses 96 mm. Check it: across the outer edges of both magnets, calipers should read about 121 mm. If it is not 119–123 mm, change `spacing` before printing.
- **Arm:** one magnet sits past the closed end of the case, in a tapered arm of the base.
- **Handling:** each magnet has about 2.7 times the volume of an 18 × 3 mm one. Follow the handling advice below with extra care, and wear gloves or use a spacer when bringing the two near each other.

| Magnets left | From the lid side |
| --- | --- |
| ![25 mm version holding a T7, with the arm past the closed end](images/25mm-assembled.png) | ![See-through view of the lid side with two large magnets, one of them in the arm](images/25mm-magnets-left.png) |

![25 mm version: 96 mm magnet spacing, 123.7 mm length, and a section with a 0.4 mm floor, 5.0 mm pocket and 1.0 mm roof](images/25mm-layout.svg)

![Both 25 mm holders on the port side of the lid, with the cable toward the hinge or away from it](images/25mm-lid-position.svg)

## Both magnet sizes in one project

[t7-magnetic-holder-both-sizes-A1-mini.3mf](t7-magnetic-holder-both-sizes-A1-mini.3mf) has everything on seven plates: 1 to 3 are the 18 × 3 mm holder with magnets left, the one with magnets right and their test strip, 4 to 6 are the same for 25 × 4.5 mm magnets, and 7 is the cable cap. Each plate keeps the pause for its own magnets: layer 19 on plates 1 to 3, layer 27 on plates 4 to 6.

## Dimensions

![Magnet spacing of 82 mm, outer size, and a section showing the 0.4 mm floor, 3.4 mm pocket and 1.0 mm roof](images/layout.svg)

The section is not to scale horizontally. The holder stands 16.0 mm off the lid.

## Print

Open the project for the version you want, [magnets right](t7-magnetic-holder-A1-mini.3mf) or [magnets left](t7-magnetic-holder-magnets-left-A1-mini.3mf). Each is set up for the Bambu Lab A1 mini with a 0.4 mm nozzle, 0.2 mm layers, 3 walls, 25% infill, PLA and no supports. Print the parts as placed, with the lid side down.

- **Magnets right** has three plates: the holder, a test strip with the same two magnet pockets, and the cable cap. Print the strip first.
- **Magnets left** has two plates: the holder and the cable cap. The strip and the cap are the same for both versions, so print them only once.

**Mark the magnets first.** The spots on the lid may attract only one face of a magnet. Let both magnets settle on the lid, then put a pen mark on the face you can see. Keep track of which magnet belongs to the spot nearer the hinge. Repeat this if you move the holder to the other side of the lid, because the poles there may differ.

**The holder and strip plates pause by themselves after layer 18, at 3.6 mm, with the pockets still open.** The pause marker is on layer 19, where the pockets are also still open. Layer 20 is the first one that seals them. When the printer stops:

1. Leave the plate where it is and the bed warm.
2. Put a tiny drop of super glue in each pocket.
3. Bring one magnet at a time to its pocket and keep the other one well away. Lower it in flat with a wooden or plastic tool, **marked face up**. It will be pulled down toward the steel plate, so keep your fingers out from under it. The lid side is on the print bed. Each magnet must sit below the top surface.
4. Let the glue set, so that no magnet can jump to the steel nozzle, then resume.

If you change the layer height, move the pause in the sliced preview to the last layer where the pockets are still open.

## Test, then mount

1. Lower the finished test strip onto the lid. Both ends should hold, and the strip should resist sliding.
2. Print the holder. Try it on the lid empty, then with the drive, over something soft.
3. Slide the drive in from the open end and press in the cap.
4. Check that the Mac does not go to sleep and that a light tug on the cable does not move the holder.

If it slides, add a thin silicone or rubber pad at the side away from the magnets.

## Handling these magnets

- **Slide the holder off sideways** instead of pulling it straight off, and lower it on gently. The lid panel is thin.
- Take it off before closing the MacBook for travel, and never put it on the keyboard, palm rest or screen.
- If a magnet pushes away from its spot, turn it over. Do not force it.
- Keep it at least 15 cm from pacemakers and other implants, and away from magnetic-stripe cards and hard disks.
- Keep loose magnets away from children. Swallowed magnets are a medical emergency.

## Other magnets or spacing

Edit `SIZES` at the top of [make-holder.py](make-holder.py): `d` and `h` are the magnet's diameter and height, `spacing` the distance between the centers.

Then rebuild. The pockets, base, test strip and pause height all follow:

```sh
pip install numpy scipy trimesh manifold3d shapely networkx mapbox_earcut
python3 make-holder.py && python3 make-3mf.py
```

This replaces every 3MF project, including changes saved from Bambu Studio. To rebuild one, add its file name after `make-3mf.py`.

The cooling slot next to the magnets shortens itself when wide magnets need the room. Update the drawings and the pause height in this guide afterwards.

## Files

| File | Purpose |
| --- | --- |
| [t7-magnetic-holder.stl](t7-magnetic-holder.stl) | Holder, magnets right |
| [t7-magnetic-holder-magnets-left.stl](t7-magnetic-holder-magnets-left.stl) | Holder, magnets left |
| [t7-cable-cap.stl](t7-cable-cap.stl) | RedWizard's end cap, unchanged |
| [magnet-fit-test.stl](magnet-fit-test.stl) | Test strip: the two pockets without the case |
| [t7-magnetic-holder-25mm-magnets-left.stl](t7-magnetic-holder-25mm-magnets-left.stl) | Holder for 25 × 4.5 mm magnets, magnets left |
| [t7-magnetic-holder-25mm-magnets-right.stl](t7-magnetic-holder-25mm-magnets-right.stl) | Holder for 25 × 4.5 mm magnets, magnets right |
| [magnet-fit-test-25mm.stl](magnet-fit-test-25mm.stl) | Test strip for 25 × 4.5 mm magnets |
| [make-holder.py](make-holder.py) | Builds the STLs from the original file |
| [make-3mf.py](make-3mf.py) | Builds the projects and their pauses |
| [design-notes.md](design-notes.md) | Why it is built this way, and notes for a TPU version |

The STLs carry no pause. Use the 3MF, or add the pause yourself.
