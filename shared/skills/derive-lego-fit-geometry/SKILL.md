---
name: derive-lego-fit-geometry
description: Infer the contact geometry and clearances of an assembled LEGO model from instructions, part inventories, and measurements. Use to size a fitted stand, cradle, display mount, or accessory.
---

1. Identify the exact set and assembly variant. Inspect the relevant PDF pages visually, following the parts from their installation through the finished build. Compare multiple views to establish contact surfaces, symmetry, protrusions, and moving parts in their intended poses.
2. Match the contact parts to the inventory. Record nominal dimensions from their catalog entries. If an inventory page shows browser verification, try a public indexed variant and cross-check with the instruction parts list. Report any source you could only partly access.
3. Infer assembled dimensions from repeated known pitches on the same plane and projection direction. For wheelbase, compare the axle centers with consecutive hole or stud centers in a near-orthographic view. Standard LEGO stud pitch is 8 mm. Avoid measuring precision fit from retail overall dimensions or raw pixel ratios across different axes or planes.
4. Record the useful fit dimensions and cite the parts and instruction pages beside them. Distinguish catalog dimensions, drawing estimates, direct measurements and tolerances. Carry uncertainty into the clearance or the next physical fit check.
5. In this repository, use `make lego-set SET_ID=11206` with the actual numeric set ID to create or locate `lego/<set-id>/`. Save fit notes there and reference documents in its `sources/` subdirectory.
