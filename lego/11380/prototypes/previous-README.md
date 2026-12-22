# LEGO 11380 two-wheel stand — fit trial

This version uses the user's fit feedback: front seat centers **73 mm**, rear seat centers **93 mm**. Both wheels are raised about **15.5 mm above the table**, with about **7.5 mm above the 8 mm base** (assuming the observed 241 mm wheel outside diameter). The short jigs previously showed adequate tire clearance, but the complete assembly has not yet been printed or pedal-tested.

## Complete A1 mini project

[11380-all-parts-A1-mini.3mf](prototyping/11380-all-parts-A1-mini.3mf) contains all six physical pieces on six separate A1 mini plates: front stand, rear stand, two front rail halves and two rear rail halves. It uses the A1 mini 0.4 mm nozzle, 0.28 mm Extra Draft process and enabled supports. Bambu Studio sliced all six plates successfully. Open the project and check the preview and filament choice before printing; this is still a fit-trial design. Regenerate with [make-a1-mini-project.py](make-a1-mini-project.py).

## Printable pieces

| Piece | Quantity | File | Purpose |
| --- | ---: | --- | --- |
| Front stand | 1 | [3MF](11380-front-stand.3mf) · [STL](11380-front-stand.stl) | Two open 8 mm axle seats; 73 mm centers |
| Rear stand | 1 | [3MF](11380-rear-stand.3mf) · [STL](11380-rear-stand.stl) | Left open 8 mm seat; right closed 9 × 12 mm oval; 93 mm centers |
| Rear rail half | 2 | [3MF](11380-connector-rail-rear-half.3mf) · [STL](11380-connector-rail-rear-half.stl) | Runs forward from rear stand, with lower half-lap at its forward tip |
| Front rail half | 2 | [3MF](11380-connector-rail-front-half.3mf) · [STL](11380-connector-rail-front-half.stl) | Runs back from front stand, with upper half-lap at its rear tip |

Each stand is **156 × 80 mm** on the table and **144/146 mm high**. Each rail is **16 × 175 × 8 mm**. The parts individually fit a 180 mm A1 mini bed. Both stand bases have the same central bridge, dividing the open base area into two shorter windows while keeping the bridge below the tire. Each lateral diagonal brace now meets the base through a tapered foot, including where its former tip fell into a base opening. The contact uprights also have fore-aft diagonal braces. See [assembly layout](11380-assembly.svg). Source: [make-stand.py](make-stand.py). Previous trials and their original notes are in [prototyping](prototyping/).

## Assembly and fit

1. Place the **rear stand with its closed oval on the drivetrain/crank side**. Position the bicycle with that side facing into the room, away from the wall. Tilt the bicycle slightly to thread the rear axle into the closed oval, then lower the other rear axle end into its open saddle. The oval is elongated vertically to allow this maneuver. Hold the model while testing.
2. Seat the front axle ends in the front stand's open saddles. Check that the front fork does not spread. Align the wheels straight and measure **360 mm axle center to axle center** as the trial rail layout assumes.
3. Set two rear rail halves alongside the two stand bases, and two front halves overlapping them. The 30 mm complementary half-laps form a flush joint. Each side rail starts 10 mm before its rear anchor and ends 10 mm after its front anchor; align the small printed pilots with the stand-base pilots. The rail centerlines run 12 mm from the outside edges of the bases.
4. Check the fit and the full pedal revolution. Clamp rails and bases, then use their printed pilot holes to guide drilling for your chosen fasteners. For M4 clearance, drill about **4.2 mm** through the assembled pieces, use **eight M4 bolts with washers and locknuts** (two stand anchors and two lap bolts per side), and tighten without distorting the printed parts. An optional wall fixing should be attached to a separate suitable bracket; the wall-side rail and drive-side rail remain distinct.
5. Rotate each wheel and pedal slowly by hand. Observe spokes, rotors, chain, tire and handlebar clearances. Confirm the bike stays seated and the stand stays flat while pedaling. Do not leave it unsupported until those checks pass.

The individual 3MF files are generic geometry containers; the combined A1 mini project above includes a printer/process preset and supports. The printed pilots are locating guides, not finished M4 clearance holes.

## Design status

The widths are the **requested next iteration**, not yet verified by a print. The rear closed oval is a retention experiment; if insertion forces the frame apart, do not force it. The final assembly assumes the wheelbase and axle height inferred from photos. The earlier OEM rear axle display stand is not integrated; this design carries both axle ends to lift both wheels.

## Direct wall mount revision

The **wall-mounted version** is [11380-wall-mount-A1-mini.3mf](11380-wall-mount-A1-mini.3mf), with **14 pieces on six A1 mini plates**: both stands (plate 1), four rails (plate 2), and one wall arm plus one matching extension on each of plates 3–6. Bambu Studio's Auto Orient was applied to the saved layout. The earlier six-plate fit project is a table-top layout and does not provide wall attachment. See the [picture-led assembly diagram](11380-wall-assembly.svg) and [3D close-up of stand and arms](11380-wall-stand-assembly-3d.svg). The older mounted-bike illustration depicts the previous 198 mm reach and is not dimensionally current.

Each wall arm has a 110 mm high, 40 mm wide wall flange with four 6 mm through holes, a triangular web, and a 160 mm top member. Its shortened extension is 74 mm long with a 40 mm half-lap, producing a 194 mm total reach. The stand's flat base and its two axle uprights are **one printed piece**. Place **two complete arms underneath that base**, one along each of its 80 mm edges; no separate base is inserted into the uprights. The stand starts **22 mm** from the wall; its axle center is **approximately 100 mm** out from the wall, estimated from the ruler photos. The 156 mm stand width makes substantially smaller offsets impractical without changing plate 1. Orient the rear closed oval and crank side toward the room. Keep both wheels parallel to the wall.

Install each arm extension with its first 40 mm overlapping the wall arm's last 40 mm; the two 5 mm half-lap layers meet flush. Bolt **all three aligned lap pilots per arm**, then bolt the stand base to each arm at its two x-position pilots. The longitudinal printed rails sit **on top of the stand bases at their outer edges**, away from the wheel's centerline; their stand-end bolts pass through the same pilots. Attach the wall flanges with four substrate-appropriate screws and anchors per arm, **16 wall fixings total**. Choose screw and anchor sizes for the actual wall material; the printed 6 mm bores are only clearance, not a universal anchor specification. The 3.2–4 mm printed arm/base pilots must be drilled to suit M4 through bolts. Use washers and locknuts; do not rely on screws biting into printed plastic. Four arm assemblies require twelve lap bolts and eight stand/base bolts, and the two longitudinal rail laps require four more bolts: **24 M4 through-bolts total**.

The diagonal webs now widen gradually into the top members and extend beneath the projecting shelves to distribute load into the base. The A1 mini 0.4 mm nozzle and 0.28 mm Extra Draft preset are embedded with supports disabled, 6 wall loops, 35% gyroid sparse infill, 4 top shell layers and 3 bottom shell layers, matching the edited project. Bambu Studio CLI sliced all six plates successfully; inspect the layer preview before printing. The [preliminary strength estimate](strength-review.md) used the former 198 mm offset and overstates gravity bending for this shorter reach, but it does not establish pedal-load safety. The printed joint and the actual wall fixing have **not** been physically load tested. Check the real handlebar, pedal and brake envelope against the wall before drilling: moving the bike 98 mm closer can cause parts to touch the wall. Do not mount the bike or pedal it until all four arm joints and the wall fixings are securely installed and the complete assembly passes a gentle hand test.

### Which holes connect which pieces

See [A: arm-to-stand holes](11380-arm-to-stand-holes.svg) and [B: rail-to-stand holes](11380-rail-to-stand-holes.svg). Looking down at each stand base, its four pilot holes are at x = 12/144 mm across the base and y = 10/70 mm along the bicycle. The two arm assemblies sit **under** the y = 10 and y = 70 rows, with one bolt at each x position. The rear rail ends bolt through the **y = 70 rear-stand row**; the front rail ends bolt through the **y = 10 front-stand row**. At those four positions the stack is **rail on top → stand base → arm shelf underneath**, held by a single bolt per position. The other four stand bolts pass through stand base and arm shelf only. The three close-together lap holes in each arm assembly join the wall arm to its extension; they are **not stand holes**.

1. Make four identical arm assemblies: overlap each wall arm with an extension by 40 mm and bolt their **three aligned lap holes**. Keep the two stand attachment holes on each assembly unobstructed.
2. Place two arms under the rear stand, one under each 80 mm base edge. Align their near/far holes with the four base pilots. Repeat under the front stand. Keep the rear closed axle oval on the crank/room side.
3. Lay out the stands 360 mm axle-center to axle-center. Put the **rear rail halves** on the two outer x edges, starting at the rear stand's forward (y = 70) row. Put the **front rail halves** on those same edges, ending at the front stand's rearward (y = 10) row. Their 30 mm half-laps meet in the middle.
4. Drill the aligned printed pilots for the chosen M4 through-bolts. Bolt each of the **four rail ends** through rail, stand base and arm; bolt the **other four stand corners** through stand base and arm. Add **two bolts at each rail half-lap**. Use washers and locknuts; do not rely on screws biting into printed plastic.
5. Hold the assembled frame level against the wall, mark the four holes in each wall flange (16 in all), then fix it using anchors chosen for the actual wall. Support the bike independently while checking the axle seats, wheel rotation and full pedal travel.

### Bolt lengths for the printed parts

Lengths are measured under the bolt head. These assume ordinary M4 washers on both sides, a standard M4 locknut, and at least one thread protruding; verify with the actual hardware before drilling.

| Joint | Printed thickness | Quantity | Suggested bolt |
| --- | ---: | ---: | --- |
| Arm-to-extension half-lap | 5 + 5 = 10 mm | 12 | M4 × 20 mm |
| Rail-to-rail half-lap | 4 + 4 = 8 mm | 4 | M4 × 20 mm |
| Stand base to arm, without rail | 8 + 10 = 18 mm | 4 | M4 × 30 mm |
| Rail + stand base + arm | 8 + 8 + 10 = 26 mm | 4 | M4 × 35 mm |

The wall flanges are 12 mm thick and have 6 mm through holes. Wall screw length and anchor type depend on the substrate. For example, a **6 × 50 mm nylon plug in suitable solid masonry** would need a screw around **4.5 × 70 mm** after allowing for the 12 mm flange and washer; verify the plug maker's installation instructions and the actual wall. Do not treat this example as a specification for plasterboard, hollow brick or unknown walls.

Sources: [wall-arm generator](make-wall-mount.py) and [combined 3MF generator](make-a1-mini-project.py). Individual files: [wall arm STL](11380-wall-arm.stl), [wall arm 3MF](11380-wall-arm.3mf), [extension STL](11380-wall-arm-extension.stl), [extension 3MF](11380-wall-arm-extension.3mf).
