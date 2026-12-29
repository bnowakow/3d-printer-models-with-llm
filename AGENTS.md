# 3D model project instructions

For browser-based Computer Use, always use Google Chrome. Do not select another browser unless the user explicitly changes this preference.

For every 3MF project, run **Auto Orient** on every printable model in Bambu Studio **before saving the project**. Then arrange compatible parts together to use as few plates as practical. Check that every part rests on the build plate, fits within the selected printer's build volume, and does not overlap another part or the printer's exclusion areas. For projects with multiple plates, confirm that every intended plate contains the correct parts. Save only after verifying the final orientation and plate layout in the 3MF.

Use Computer Use to open and slice every plate in Bambu Studio. Inspect the sliced preview for unsupported overhangs or bridges. If a model needs supports, enable supports for the relevant plate or object, slice again to verify them, and save that setting in the 3MF. Confirm the printer preset, orientation, plate contents, and support setting in the saved project.

## Images and diagrams

Every project's README must show its models with embedded images, not only links to them:

- At least one image of each current model or of the assembled project.
- A diagram wherever dimensions, fit, assembly or mounting matter, such as a labelled exploded view or a dimensioned top or side view.
- An image for the project in the table in the main [README.md](README.md). Keep these images in `images/`.

When you add a model, add its images and diagrams in the same change. When you change a model's geometry, update every image and diagram that shows it. Take dimensions from the model source or the exported mesh, and give each image descriptive alt text.
