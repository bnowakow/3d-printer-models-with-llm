# Lexar E300 holder for a MacBook lid

A fork of the [Samsung T7 holder](../samsung-t7-macbook-holder/README.md), resized for the [Lexar E300 M.2 SSD enclosure](https://www.lexar.com/global/products/Lexar-E300-M-2-SSD-Enclosure/). A thin base stays on the lid, held by four Command strips. The drive holder clicks onto it with four pairs of 10 × 1 mm magnets, and four pegs stop it from sliding.

The drive holder and cap **adapt RedWizard's [Samsung T7 External Drive Case with Cable Holder](https://makerworld.com/en/models/183816-samsung-t7-external-drive-case-with-cable-holder)**, shared under **CC BY-NC-SA 4.0**: credit RedWizard, no commercial use, share alike. See [LICENSE.md](LICENSE.md).

**Status: prototype, not printed yet.** The size comes from Lexar's specification, not from a measured drive. Print the fit test first.

| Assembled | Apart |
| --- | --- |
| ![E300 in the holder on its base, with strip tabs sticking out on every side](images/assembled.png) | ![Strips, base with four pegs, drive holder, cable cap and drive, pulled apart](images/exploded.png) |

| Base, lid side | Drive holder, base side |
| --- | --- |
| ![Lid side of the base with one strip along each short end and two across the middle](images/base-lid-side.png) | ![Underside of the drive holder with four peg holes and two long cooling slots](images/holder-base-side.png) |

| Cable cap, drive side | Fit test, with the cap |
| --- | --- |
| ![Cable cap with a tapered plug and one wide opening](images/cable-cap.png) | ![Short piece of the holder with the cable cap in front of it](images/test-fit.png) |

## What you need

- **Eight 10 × 1 mm neodymium magnets**, four in each part
- **Four small Command strips**, 46 × 16 mm including the pull tab
- Super glue
- Bambu PETG Translucent filament

## Dimensions

![Base of 43.6 by 123 mm with magnets in the corners and four strips, and a section across the drive, holder and base](images/layout.svg)

Together the parts stand 19.8 mm high, plus the thickness of the strips. With the pull tabs they need about 68 × 147 mm of free lid.

| | Lexar's specification | Pocket |
| --- | --- | --- |
| Width | 38 mm | 38.8 mm |
| Height | 12 mm | 12.8 mm |
| Length | 115 mm | 116 mm behind the cap |

The pocket has the same play in width and height as the T7 holder. It is for the bare aluminium enclosure, **without the rubber bumper**. If your drive measures differently, change `DRIVE_W`, `DRIVE_L` or `DRIVE_H` in [make-holder.py](make-holder.py).

What changed from the T7 holder:

- The base is too narrow for strips side by side, so two of the four strips run across the middle.
- The cable opening is 26 × 8 mm. It leaves room for the plug and should keep the activity light visible.
- The cooling slots are longer. An NVMe drive usually runs warmer than a T7.
- It prints in transparent PETG instead of PLA, which stands more heat.

Magnets, pegs, strip insets, wall thickness and the cap's 0.15 mm press fit are the same.

## Print

Open [e300-two-part-holder-A1-mini.3mf](e300-two-part-holder-A1-mini.3mf). It is set up for the Bambu Lab A1 mini with a 0.4 mm nozzle, 0.28 mm layers, 3 walls, 25% infill, Bambu PETG Translucent and automatic supports. Print the parts as placed, on the textured PEI plate.

Keep PETG dry, or it strings and turns cloudy. It prints more slowly than the PLA of the T7 holder. Bambu's preset does not support the Cool Plate.

- **Plate 1** has the fit test and the cable cap. Print this first.
- **Plate 2** has the base and the drive holder. One pause serves all eight magnets.

**Try the fit test before plate 2.** Slide it over both ends of the bare drive. It should move without force and not lift off. Then press in the cap: it should stay in when you shake the piece. Check that your cable reaches the port through the cap. The cap from this plate is the final one, so keep it.

The magnets and pegs are those of the T7 holder. To check them first, print plate 2 of the [T7 project](../samsung-t7-macbook-holder/t7-two-part-holder-A1-mini.3mf).

**Mark the magnets first.** Put all eight in one stack and mark the same face of each, for example the top one as you take them off. In every pocket, on both parts, the marked face goes **up**. The parts then attract. One magnet the wrong way round pushes its corner apart.

**Plate 2 pauses by itself after layer 6, at 1.6 mm, with the pockets open.** When the printer stops:

1. Leave the plate where it is and the bed warm.
2. Put a tiny drop of super glue in each pocket.
3. Press in one magnet at a time, marked face up, with a wooden or plastic tool. Each must sit below the surface.
4. Let the glue set, then resume.

Remove any support from the strip insets and peg holes.

## Mount

1. Click the base and the empty holder together to check all four corners.
2. Clean the lid with isopropyl alcohol and let it dry. Keep the base clear of the lid edges and the hinge.
3. Stick a strip in each inset with its pull tab past the edge of the base. Press the base onto the lid, then follow the waiting time on the pack.
4. Click on the holder, slide in the drive with its port at the open end and press in the cap. Test it over something soft first.

**To take the holder off,** lift one edge so that it tilts away. Pulling it straight off loads the strips.

**To remove the base,** take the holder off, then stretch each tab slowly along the lid, one strip at a time. Never pull a tab away from the lid or pry the base.

- **Watch the heat.** Command strips can soften above 40 °C, well before PETG does. Feel the drive and the base after the first long transfer. If the drive gets hot, take the holder off the lid for long transfers.
- 3M does not list laptops as a use, so check the strips now and then.
- Keep the magnets away from implants such as pacemakers, magnetic-stripe cards and children.

## Files

| File | Purpose |
| --- | --- |
| [e300-base.stl](e300-base.stl) | Base with strip insets, pegs and four magnet pockets |
| [e300-drive-holder.stl](e300-drive-holder.stl) | Drive holder with peg holes and four magnet pockets |
| [e300-cable-cap.stl](e300-cable-cap.stl) | Cable cap |
| [test-fit.stl](test-fit.stl) | 15 mm piece of the holder, to try the drive and the cap |
| [make-holder.py](make-holder.py) | Builds the STLs, with shared shapes from the T7 holder's script |
| [make-3mf.py](make-3mf.py) | Builds the project and its pause. It replaces changes saved from Bambu Studio |
| [filament-petg-translucent.json](filament-petg-translucent.json) | Bambu's PETG Translucent settings for the A1 mini, used by make-3mf.py |
