# LEGO 10281 Bonsai Tree wall shelves

Two alternatives, each a **single printable piece screwed directly into the wall**. One holds the black pot without the brown LEGO base; the other holds the assembled pot and brown base. Do not put loose soil tiles on the model while moving or mounting it.

![Top views of both wall shelves, their fit areas, low retaining lips and wall edge](10281-fit-and-wall-mount.svg)

| Version | Estimated clear fit area | Outer size (W × wall projection × height) | Files |
| --- | ---: | ---: | --- |
| Pot only | 134 × 104 mm | 150 × 121 × 92 mm | [STL](10281-wall-shelf-pot-only.stl) · [generic 3MF](10281-wall-shelf-pot-only.3mf) |
| Complete set with brown base | 160 × 132 mm | 176 × 149 × 92 mm | [STL](10281-wall-shelf-complete-set.stl) · [generic 3MF](10281-wall-shelf-complete-set.3mf) |

**Fit is unverified.** The 134 × 104 mm and 160 × 132 mm contact envelopes are starting estimates, not dimensions supplied by LEGO. LEGO specifies the *whole tree* at over 18 cm high, 21 cm long and 20 cm wide. Measure the actual black pot and brown stand in the directions indicated above and leave about 1–2 mm of play. A change to `VARIANTS` in [make-mounts.py](make-mounts.py) regenerates both meshes; regenerate the drawing with [make-diagram.py](make-diagram.py). The 5 mm front/side lips retain the base against casual sliding, but this is an open shelf, not a positive clamp. Check the center of mass remains inside the shelf and branches clear the wall.

## Print and installation

1. Import the relevant STL/3MF into Bambu Studio at 100%. The 3MF files are generic mesh containers, **not saved A1 mini printer projects**. Run Auto Orient, ensure the entire part is on one 180 × 180 mm plate, slice, inspect bridges/overhangs, and enable supports if your orientation needs them. Use a tough material such as PETG; use at least six perimeters and substantial top/bottom shells. The larger version spans 176 mm across, leaving little margin on an A1 mini.
2. Before drilling, place the intended assembled set on the printed shelf. Confirm the full footprint rests flat, clears the lips and wall, and cannot tip forward. The shelf cannot be considered fit tested from the CAD alone.
3. Hold the wall flange flush and level. Transfer the four **Ø5.4 mm through holes** (two near each end, at 17 and 77 mm above the bottom edge). Fix with four M5 screws, washers and wall anchors selected for the actual wall substrate. Screw lengths depend on the anchor, wall and the 10 mm printed flange. Avoid drywall-only anchors for a projecting shelf.
4. Gently load the installed shelf before placing the LEGO set, then check for flex and loosening. The two diagonal gussets under the deck transfer load to the flange. No physical load test has been performed.

The CAD prints as one watertight mesh per alternative. Files are in millimeters, with the bottom of the wall flange at Z=0. The official set information and building instructions are available on [LEGO's 10281 page](https://www.lego.com/en-pl/product/bonsai-tree-10281) and [instructions page](https://www.lego.com/en-us/service/building-instructions/10281).
