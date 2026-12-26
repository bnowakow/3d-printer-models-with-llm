# Samsung T7 holder for a MacBook lid

A two-part holder for the outside of a MacBook lid. A thin base stays on the lid, held by four Command strips. The drive holder clicks onto it with four pairs of 10 × 1 mm magnets, and four pegs stop it from sliding. Pull the holder off for travel and leave the base on.

The drive holder **modifies RedWizard's [Samsung T7 External Drive Case with Cable Holder](https://makerworld.com/en/models/183816-samsung-t7-external-drive-case-with-cable-holder)** (MakerWorld 183816), shared under **CC BY-NC-SA 4.0**: credit RedWizard, no commercial use, share alike. See [LICENSE.md](LICENSE.md).

**Status: prototype, printed. The cable cap is too loose; tighter versions are being tested, see below.** An earlier design gripped the lid with magnets alone. It does not work and is kept in [`not-working/`](not-working/README.md).

| Assembled | Apart |
| --- | --- |
| ![T7 in the holder on its base, with strip tabs sticking out at the short end](images/assembled.png) | ![Strips, base with four pegs, drive holder with cap, and the drive, pulled apart](images/exploded.png) |

| Base, lid side | Drive holder, base side |
| --- | --- |
| ![Lid side of the base with two strips at each short end](images/base-lid-side.png) | ![Underside of the drive holder with four peg holes and two cooling slots](images/holder-base-side.png) |

## What you need

- **Eight 10 × 1 mm neodymium magnets**, four in each part
- **Four small Command strips**, 46 × 16 mm including the pull tab
- Super glue

## Dimensions

![Base of 62.6 by 92.4 mm with magnets in the corners and strips between them, and a section through the 2.2 mm base and 2.4 mm holder floor](images/layout.svg)

The section is not to scale horizontally. Together the parts stand 15.8 mm high, plus the thickness of the strips.

The strip insets are 0.6 mm deep, so any thicker strip touches the lid. They assume a 12 mm pull tab. If yours differs, change `STRIP_TAB` in [make-holder.py](make-holder.py).

## Print

Open [t7-two-part-holder-A1-mini.3mf](t7-two-part-holder-A1-mini.3mf). It is set up for the Bambu Lab A1 mini with a 0.4 mm nozzle, 0.28 mm layers, 3 walls, 25% infill, PLA and automatic supports. Print the parts as placed.

- **Plate 1** has the base and the drive holder. One pause serves all eight magnets.
- **Plate 2** has a small test pair: one magnet and one peg of each part. Print this first.
- **Plate 3** has the cable cap. It is RedWizard's cap, so one from an earlier print is the same. It is too loose in this open-front holder.

**Mark the magnets first.** Put all eight in one stack and mark the same face of each, for example the top one as you take them off. In every pocket, on both parts, the marked face goes **up**. The parts then attract. One magnet the wrong way round pushes its corner apart.

**Plates 1 and 2 pause by themselves after layer 6, at 1.6 mm, with the pockets open.** The pause marker is on layer 7, where the pockets are also still open. Layer 8 seals them. When the printer stops:

1. Leave the plate where it is and the bed warm.
2. Put a tiny drop of super glue in each pocket.
3. Press in one magnet at a time, marked face up, with a wooden or plastic tool. Each must sit below the surface.
4. Let the glue set, then resume.

## Tighter cable cap: fit test

RedWizard's cap relies on friction in a closed case. This holder is open at the front, so the cap barely grips. [t7-cap-fit-test-A1-mini.3mf](t7-cap-fit-test-A1-mini.3mf) prints four tighter, full-size caps on one plate, without pauses. They fit a holder that is already printed.

![Four cable caps with one to four dots on the inner end, the fourth with small ribs on its round ends](images/cap-fit-test.png)

| Dots | Extra on every side | Plug width |
| --- | --- | --- |
| None (original) | 0 mm | 57.8 mm |
| 1 | 0.15 mm | 58.1 mm |
| 2 | 0.30 mm | 58.4 mm |
| 3 | 0.45 mm | 58.7 mm |
| 4 | 0.15 mm, plus 0.4 mm ribs on the round ends | 58.9 mm over the ribs |

Try them in the order 1, 2, 4, 3, without the drive. Pick the first one that stays in when you shake the holder and tug lightly on a plugged-in cable. Stop if the side rails spread or turn white. The ribs on cap 4 flatten a little the first time, so push it in once and then judge it.

## Mount

1. Click the test pair together. It should hold, and the peg should go in without force.
2. Click the base and the empty holder together to check all four corners.
3. Clean the lid with isopropyl alcohol and let it dry. Keep the base clear of the lid edges and the hinge.
4. Stick a strip in each inset with its pull tab past the edge of the base. Press the base onto the lid, then follow the waiting time on the pack.
5. Click on the holder, slide in the drive and press in the cap. Test it over something soft first.

**To take the holder off,** lift one edge so that it tilts away. Pulling it straight off loads the strips.

**To remove the base,** take the holder off, then stretch each tab slowly along the lid, one strip at a time. Never pull a tab away from the lid or pry the base.

- Command strips can soften above 40 °C. Do not leave the holder in the sun or a hot car.
- 3M does not list laptops as a use, so check the strips now and then.
- Keep the magnets away from implants such as pacemakers, magnetic-stripe cards and children.

## Files

| File | Purpose |
| --- | --- |
| [t7-base.stl](t7-base.stl) | Base with strip insets, pegs and four magnet pockets |
| [t7-drive-holder.stl](t7-drive-holder.stl) | Drive holder with peg holes and four magnet pockets |
| [t7-cable-cap.stl](t7-cable-cap.stl) | RedWizard's end cap, unchanged |
| [test-base.stl](test-base.stl), [test-holder.stl](test-holder.stl) | Test pair, with the same pockets, peg and hole as in the section above |
| [cap-fit-1.stl](cap-fit-1.stl), [2](cap-fit-2.stl), [3](cap-fit-3.stl), [4](cap-fit-4.stl) | Tighter cable caps for the fit test |
| [make-cap-test.py](make-cap-test.py) | Builds the tighter caps and their project |
| [make-holder.py](make-holder.py) | Builds the STLs from RedWizard's file in `not-working/source/` |
| [make-3mf.py](make-3mf.py) | Builds the project and its pauses. It replaces changes saved from Bambu Studio |
