# Samsung T7 magnetic holder for a MacBook lid

A low holder that keeps a Samsung T7 on the outside of a 16-inch MacBook Pro lid. Two 18 × 3 mm neodymium magnets are sealed along one long side of the print. They sit over the two spots on the side edge of the lid where magnets hold. The rest of the lid is plain aluminum, and nothing is glued to it.

This project **modifies RedWizard's [Samsung T7 External Drive Case with Cable Holder](https://makerworld.com/en/models/183816-samsung-t7-external-drive-case-with-cable-holder)** (MakerWorld 183816). The original file is kept in [`source/`](source/). The remix is shared under **CC BY-NC-SA 4.0**, the license of the original: credit RedWizard, no commercial use, share alike. See [LICENSE.md](LICENSE.md) for the list of changes.

**Status: prototype.** The dimensions are checked in the model, but the fit and the magnet grip have not been tested in print. Print the test strip first.

![T7 in the holder, with the front of the drive open and the cable cap fitted](images/assembled.png)

| Original case by RedWizard | This remix, apart | Magnets, seen from the lid side |
| --- | --- | --- |
| ![Original orange T7 case with a cable strapped to its front](images/source-preview.jpg) | ![Holder, drive and cable cap pulled apart along the slide-in direction](images/exploded.png) | ![See-through view of the lid side with two round magnets along one long edge](images/magnets.png) |

## Position on the lid

![Holder on the port side of the lid, over two magnet spots 82 mm apart, with the cable toward the hinge](images/lid-position.svg)

The spacing was measured from four photos of the lid, scaled to its 355.7 × 248.1 mm size or to the 18 mm magnets. They gave 81–83 mm, and the design uses 82 mm. Both side edges have the two spots, at about the same height.

The holder reaches about 2 mm past the side of the lid. The cable points toward the hinge on the port side (MagSafe), and away from it on the other side.

**On the port side only the cap keeps the drive from sliding down.** Check that the cap fits tightly before you trust it, and tape it for the first tests. On the other side gravity holds the drive in.

## Dimensions

![Magnet spacing of 82 mm, outer size, and a section showing the 0.4 mm floor, 3.4 mm pocket and 1.0 mm roof](images/layout.svg)

The section is not to scale horizontally. The holder stands 16.0 mm off the lid.

## Print

Open [t7-magnetic-holder-A1-mini.3mf](t7-magnetic-holder-A1-mini.3mf). It is set up for the Bambu Lab A1 mini with a 0.4 mm nozzle, 0.2 mm layers, 3 walls, 25% infill, PLA and no supports. Print the parts as placed, with the lid side down.

- **Plate 1** has the holder and the cable cap.
- **Plate 2** has a test strip with the same two magnet pockets. Print this first.

**Mark the magnets first.** The spots on the lid may attract only one face of a magnet. Let both magnets settle on the lid, then put a pen mark on the face you can see. Keep track of which magnet belongs to the spot nearer the hinge. Repeat this if you move the holder to the other side of the lid, because the poles there may differ.

**Both plates pause by themselves after layer 18, at 3.6 mm, with the pockets still open.** The pause marker is on layer 19, where the pockets are also still open. Layer 20 is the first one that seals them. When the printer stops:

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

Edit the values at the top of [make-holder.py](make-holder.py):

```python
MAGNET_D, MAGNET_H = 18.0, 3.0
MAGNET_SPACING = 82.0
```

Then rebuild. The pockets, base, test strip and pause height all follow:

```sh
pip install numpy scipy trimesh manifold3d shapely networkx mapbox_earcut
python3 make-holder.py && python3 make-3mf.py
```

The cooling slot next to the magnets shortens itself when wide magnets need the room. Update the drawings and the pause height in this guide afterwards.

## Files

| File | Purpose |
| --- | --- |
| [t7-magnetic-holder.stl](t7-magnetic-holder.stl) | Holder with two closed magnet pockets |
| [t7-cable-cap.stl](t7-cable-cap.stl) | RedWizard's end cap, unchanged |
| [magnet-fit-test.stl](magnet-fit-test.stl) | Test strip: the two pockets without the case |
| [make-holder.py](make-holder.py) | Builds the STLs from the original file |
| [make-3mf.py](make-3mf.py) | Builds the project and its pauses |
| [design-notes.md](design-notes.md) | Why it is built this way, and notes for a TPU version |

The STLs carry no pause. Use the 3MF, or add the pause yourself.
