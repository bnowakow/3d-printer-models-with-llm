# Design notes

**Outcome: this design does not work and was set aside on 26 December 2026.** The notes below were written before that.

Background and decisions from the planning conversation of 25 December 2026.

## Use

- The holder goes on the outside of the lid while the MacBook is in use. It comes off for travel.
- It carries a Samsung T7: 85 × 57 × 8 mm. Samsung lists 72 g in the current datasheet and 58 g in an older one.
- Target: 16-inch MacBook Pro, lid 355.7 × 248.1 mm.

## Where it sticks

- The lid is aluminum. In testing, magnets held only at two spots on the side edge.
- Photos with 10 mm magnets on one side gave a spacing of 81.3 and 82.9 mm. Photos with 18 mm magnets on the port side gave 81.2 and 81.9 mm. The design uses 82 mm.
- The 18 mm magnets settle with their centers 7–10 mm from the lid edge, the 10 mm ones 4–5 mm.
- iFixit's screen replacement guide for the 2026 model does not mention lid magnets, so it could not confirm these positions. It only places the lid angle sensor near a hinge, away from these spots.

## Is it safe for the MacBook?

- Static magnets of this size do not harm the SSDs in the MacBook or the T7, or the display.
- The 18 × 3 mm magnets have over nine times the volume of the 10 × 1 mm ones. The new risks are mechanical: snapping onto the thin lid, pinched fingers, and pulling hard on the parts glued inside the lid. Lower the holder on and slide it off.
- MacBooks sense a closed lid magnetically. A magnet in the wrong place can put the Mac to sleep until it is removed.
- Keep magnets away from magnetic-stripe cards, hard disks and medical implants. Never leave one between the screen and the keyboard.

## Decisions

- **Two 18 × 3 mm magnets**, chosen after a test print with 10 × 1 mm ones. The first plan was four 6 × 2 mm magnets on a steel plate glued to the lid; that plate is no longer needed.
- **Floor 0.4 mm:** two layers, also changed after the test print. The first version had one.
- **Pocket:** 0.2 mm wider than the magnet and 0.4 mm deeper. The marked pause layer is the last open one, so the magnet goes in before sealing whether a slicer pauses before or after the marked layer.
- **Roof 1.0 mm:** five layers between magnet and drive.
- **Polarity matters now.** The spots in the lid may themselves be magnets, so each magnet has to go in the way it settled on the lid.
- **A separate 25 × 4.5 mm version** for more grip. Those ring magnets settled about 96 mm apart and 10–11 mm from the edge, so they need their own spacing. One lands beyond the closed end. The base cannot grow past the open end instead, because the cable cap sits there.
- **Two mirrored versions**, with the magnets on the right or on the left, so the cable can point either way on either side of the lid.
- **No strap tabs:** one would stick out past the lid edge.
- **Weak point:** sliding, not pulling straight off. A tugged cable is the most likely cause of a fall, so use a short, flexible one.
- **Heat:** ordinary neodymium magnets start to weaken permanently at about 80 °C. PLA and TPU bed temperatures are safe. For PETG, keep the bed at the low end.

## Material

Prototype in PLA, then try TPU 95A. PLA softens at about 55–60 °C, so the front of the drive stays open for cooling; do not leave the holder in a hot car.

For a TPU version:

- Make the drive pocket about 0.5 mm smaller overall than the drive, so that it grips. The PLA pocket is RedWizard's original size, 57.8 × 8.8 mm.
- Make the magnet pockets 0.1 mm tighter (`clearance` in `make-holder.py`).
- Use 4 or more walls and high infill around the pockets, or the magnets can peel off one at a time.
- Super glue bonds poorly to many TPUs. The sealed roof holds the magnets once printed; the glue only keeps them down until then.
- Print slowly with dry filament.

## Why the original was changed

The original prints standing up. Lying on its back, one pause serves both magnets and the floor thickness is set by whole layers. The original front panel would then need supports inside the pocket, so it was replaced by side rails. They overlap each side of the drive by about 1.5 mm.
