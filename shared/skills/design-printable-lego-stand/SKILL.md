---
name: design-printable-lego-stand
description: Design or revise a parametric 3D-printable stand for a LEGO model and export an STL. Use for display cradles, wheel supports, or fitted LEGO stands intended for Bambu Studio or another slicer.
---

Use the measured or inferred assembled geometry and the user's desired pose. If the fit geometry needs research, use the derive-lego-fit-geometry workflow. For a bike with two aligned tires, a flat-bottomed base with open wheel cradles is a useful starting point. Size each cradle from diameter, width and spacing. Use side clearance and a flared entry where drop-in insertion is wanted. Place end stops beyond the seated tire profile and check that raised features clear the frame, clips and movable trim.

Keep fit dimensions and clearances editable in an appropriate CAD source, such as OpenSCAD. Reference parts may appear in the CAD preview. Verify that the exported STL contains only the stand. In this repository, use `make lego-set SET_ID=11206` with the actual numeric set ID to create or locate `lego/<set-id>/`. Keep set-specific CAD files, exports, previews and notes there.

Export at millimeter scale with the build-plate face at Z=0. Check bounds, watertightness, winding and connected components. Check the seated fit and insertion clearance against representative geometry. If verifying a support-free design in a slicer, disable supports explicitly and confirm that slicing succeeds and produces the intended toolpaths. For Bambu Studio CLI, use a temporary data directory and resolve inherited machine, process and filament presets before passing JSON files directly if the CLI leaves inherited fields unset.

Deliver the editable model and STL with the tested print orientation and profile. Explain which dimensions came from measurements or estimates and whether the physical fit has been tested.

For each set in this repository, deliver the editable CAD source, STL, 3MF, and a PNG rendered from the model with its fit features visible. Add a set README with links, assembly and print orientation, fit assumptions, and verification status. Save used instruction PDFs in `sources/` when downloadable and record their official links. Update the root README model index whenever a model or variant is added.
