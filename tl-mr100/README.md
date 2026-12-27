# TP-Link TL-MR100 travel case

[Two-plate A1 project](TL-MR100-A1.3mf) · [Tray](tray.stl) · [Lid](lid.stl)

![Tray with the lid lifted above it, solid strip over the antenna channel](case-exploded-preview.png)

![Packed tray from above: router bay, side stops and antenna channel with dimensions](packing-layout.svg)

Check fit before printing. [TP-Link](https://www.tp-link.com/uk/home-networking/5g-4g-router/tl-mr100/v3/) lists a 154 × 114 × 36 mm body. Measure your unit including the bare antenna sockets against the 158 × 128 × 40 mm router bay. Both antennas together, straightened and stacked with connectors at opposite ends, must fit inside 190 × 26 × 40 mm with a little clearance. Antenna dimensions are unverified.

Print both parts open side up. Bambu Studio estimates 1 h 45 min for the tray and 1 h 03 min for the lid with the included A1 PLA settings, 0.4 mm nozzle, 0.28 mm layers, two walls and no supports. Closed size is approximately 196 × 162 × 43 mm.

1. Unplug the router and unscrew both antennas by their collars. Place them in the solid-bottom channel with thin padding between them. Fill spare space with soft material to prevent rattling.
2. Place the router between the side stops and the opposite wall. Cushion the body so the sockets stay clear of the walls.
3. Align the solid lid strip over the antenna channel. Secure the slip-on lid with two elastic bands around the short dimension, one near each end. The grid protects against broad contact but leaves openings. Keep loose sharp objects away.

Both meshes passed closed-edge checks and sliced successfully. Physical fit and impact resistance remain untested. To resize the channel, edit length and antenna in generate.py and run python3 generate.py in this folder. The generator uses the adjacent command-clothes-hooks project for the A1 profile.

## Parallel print with an A1 mini

Print only plate 1 (tray) on the A1. Print [TL-MR100-lid-A1-mini.3mf](TL-MR100-lid-A1-mini.3mf) on the mini. All four parts share one plate. Bambu Studio estimates 1 h 09 min and 42.3 g of PLA on the mini with a 0.4 mm nozzle. The generator reads the installed macOS Bambu Studio profiles for the mini project.

1. Fit the two gridded caps over opposite ends of the tray, with both solid sections covering the antennas.
2. Lay the wide strip across the gap over the antennas and the narrow strip along the opposite edge. The flat faces point up. Each raised center fits between the caps, with the projecting lip outside the tray wall.
3. Loop two snug elastic bands around the short dimension, about 40 mm from each end, over both strips where they overlap the caps. Check that the four pieces stay seated before carrying.

The central 74 mm of the router bay is open between the strips. Use the original A1 lid for more coverage. The mini version has been sliced but has not been physically tested.

### Optional glue assembly

[Interactive 3D lid](mini-glue-3d.html) — open locally in a browser, drag to rotate, and move the slider to seat the strips.

![Exploded, assembled and underside views of the A1 mini lid](mini-glue-3d.png)

![Outside view of the A1 mini lid showing four glue patches and strip placement](mini-glue.png)

Dry-fit first. Each strip overlaps both caps by about 40 mm per end. Apply glue only on the solid orange patches, including the two thin patches along the rear rim. Keep the raised centers and tray free of glue. Follow the adhesive instructions for clamping and full cure before loading the case.

[Scalable diagram](mini-glue.svg)
