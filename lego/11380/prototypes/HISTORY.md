# LEGO 11380 road bike stand — geometry prototype

[OpenSCAD prototype](11380-axle-stand-prototype.scad) shows four saddles around the wheel axle areas and two longitudinal tie bars. It raises both 241 mm tires about 6.5 mm above the table, leaving the wheels free to rotate. Two saddles per axle prevent lateral rocking; the tie bars are placeholders and currently have **no fastening joints**. Do not print this as a finished stand.

The 360 mm wheelbase is 45 standard LEGO 8 mm pitches, corroborated by a published 36 cm measurement. Tire size is 241 × 12 mm. Axle height, fork contact shape, side offsets, pedal sweep and any attachment to the bicycle are estimates. Before producing STL or 3MF, inspect or measure accessible fixed frame points at both hubs, then add a positive retaining interface and printable joints to the two tie bars. Also check that the front steering remains centered and that a full pedal revolution clears the stand.

Open the source in OpenSCAD with `part="assembly"` for the overall layout. The `support` and `tie` selectors show individual unjoined pieces. Neither selector represents a validated print file.

Sources: [LEGO instructions](https://www.lego.com/en-us/service/building-instructions/11380), [LEGO product description](https://www.lego.com/en-gb/product/road-bike-11380), and [dimensioned review](https://stonewars.com/reviews/lego-icons-road-bike-11380-review/).

## Checks on your assembled bike

The orange numbers in [the visualization](11380-prototype-visualization.svg) identify the dimensions that require a physical check:

1. **Fixed contact at both axles:** Photograph the left and right sides of each hub straight on. Show the fork/frame parts that remain stationary when the wheel turns, with a ruler beside them. Measure any exposed straight section available for a saddle. The prototype's 10 mm notch is only a placeholder.
2. **Lateral spacing:** Measure between the stationary contact surfaces on opposite sides of each wheel, and note the width of each surface. The prototype currently puts saddle centers 44 mm apart at both wheels; the front and rear may differ.
3. **Attachment and stiffness:** Check where the two long bars can join the supports without touching the model. The illustrated bars currently have no connector or fastener, so this is not yet a rigid assembly.
4. **Pedal sweep:** Turn the cranks through a full revolution and measure the lowest and widest point of both pedals relative to the axle supports. Check chainring and chain clearance too.
5. **Wheel height and steering:** Confirm the wheelbase with wheels straight and measure tire outside diameter. Check whether 6.5 mm of free space under each wheel is enough for the tire to spin without rubbing, including while steering the front wheel.

A photo with a ruler from each side of the front and rear hubs is the most useful next input. Do not mount the bike on the notched prototype until the stationary contact parts are identified.

## Photo check — 19 December 2026

The user's nine photos show approximately 24 cm outside tire diameter and approximately 36 cm axle spacing, consistent with the initial dimensions. At the front fork, gray axle ends protrude beyond both red fork tips. At the rear, the gray axle end and adjacent red rear dropout are visible; the brake disc, drivetrain and spokes must remain untouched. The top view shows a much wider rear drivetrain envelope than the tire alone. The 44 mm support-center spacing and 10 mm notch in the CAD **are not validated** by these photos: the tape is angled or offset from the precise contact surfaces and cannot establish the axle-end diameter or exposed length to print tolerance.

The original design's four identical saddles are therefore only a concept. The front and rear contacts should be separate variants, with a round, shallow seat for each stationary exposed axle end (if confirmed stationary by hand) and a retaining feature that does not press on the rotating wheel. Front steering should be centered or constrained. Tie bars must connect rigidly while remaining outside the crank and chain sweep. A small axle-fit coupon is the appropriate first print before the full-height supports.

## Small fit gauges

Run `python3 make-fit-gauges.py` to regenerate the three individual STL gauges and the combined [3MF plate](11380-axle-fit-gauges.3mf). Each 24 × 10 × 11 mm coupon has a shallow 5.6 mm deep U seat. The three openings are 5.0, 5.3 and 5.6 mm, in that order along the Y direction of the 3MF plate. They lie flat at Z=0 and need no support. The 3MF is a generic mesh plate; select your **Bambu A1** printer and desired filament/profile in Bambu Studio before slicing.

Try the coupons *gently* on the exposed stationary gray axle ends at both front and rear. Do not force them over a LEGO element or let the gauge touch a rotating wheel, brake disc, chain or spoke. Record which opening sits without strain and whether the seat reaches the axle end with the 10 mm gauge thickness. A fit against a stationary end does not yet verify the full stand's stability or pedal clearance.

## Fit trial 2 — collar clearance

The first printed 5.6 mm gauge stopped short of the end on the photographed rear axle. The 10 mm gauge thickness and narrow seat could both contribute: the gray collar beside the red frame is visibly larger than the exposed tip. The revised 3MF plate contains four 28 × 5 × 14 mm gauges with 7, 8, 9, and 10 mm open seats, each 10 mm deep. Their centers are 11 mm apart on the plate in increasing order. Test each lightly against the stationary gray collar and against the exposed tip; note which surface actually bears weight, and do not force a gauge over the collar. The combined plate and individual STL files have a `v2` suffix. The source script now regenerates v2; v1 files remain for comparison.

## Rear axle fit result

On the photographed rear axle, the v2 7 mm opening barely enters and pushes the adjacent LEGO sides outward. The v2 **8 mm opening seats with slight play**. Use 8 mm as the rear trial opening; do not use 7 mm there. The current CAD source now displays an 8 mm opening for the layout, but its four identical support positions, contact depth, full-height stiffness and front axle interface remain untested. Check the v2 8 mm gauge on each exposed front axle end separately before committing to front support dimensions.

## All four axle ends

The user confirmed that the v2 **8 mm** gauge gives the same good fit at all four exposed axle ends. The 7 mm gauge flexes the adjacent LEGO assembly and must not be used. The contact opening dimension is therefore established for the next prototype. Still verify the position of each tall upright relative to the brake rotor, chain, crank and spokes, and the lateral distance between contact centers before printing a full assembled stand.

## Upright spacing measurement

See [the axle-spacing diagram](11380-measure-axle-spacing.svg). Seat one 8 mm gauge on each exposed stationary axle end of the front wheel. Measure from the left edge of the left gauge to the left edge of the right gauge; record **A**. Repeat on the rear wheel for **B**. Using the same edge on both identical 5 mm thick gauges gives the gauge center-to-center distance. Keep the bicycle upright and the tape across the axle, not diagonally along the frame. The front and rear dimensions may differ because the rear drivetrain is wider.
