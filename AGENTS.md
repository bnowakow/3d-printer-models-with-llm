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

## Codex reasoning effort

Never run the Codex CLI with the default `xhigh` effort from `~/.codex/config.toml`: not from a terminal, a skill, a Makefile or a script. Every `codex` call (`codex exec` too) sets the effort explicitly, e.g. `codex exec -c model_reasoning_effort=low ...`. The default is `low`; `CODEX_EFFORT=low|medium|high` changes it, and `xhigh` is not allowed.

## Makefiles and terminal help

- For new or edited Makefiles, make `help` the default with `.DEFAULT_GOAL := help` and declare command targets as `.PHONY`. Running `make` or `make help` only displays help; it must not start services, agents, deployments or maintenance tasks.
- Keep project-specific commands in the nearest project Makefile and repository-wide commands in the root Makefile. Keep the corresponding help entries current, with a short description of each command and its supported variables. Preserve variable overrides with `?=` where appropriate and use `$(MAKE)` for recursive calls so options, variables, dry runs and parallel execution keep working.
- Use one help palette: bold green titles (`1;32`), bold blue section headings (`1;94`), cyan command names (`36`), and plain descriptions. Reset formatting (`0`) after every highlighted span and align columns before adding ANSI escapes. In shell recipes, use `printf` for ANSI output.
- For new or edited color helpers, default to `COLOR=auto`: enable colors only for a terminal, except when `TERM=dumb`. Support `COLOR=always` to force colors and `COLOR=never` to disable them. The presence of `NO_COLOR` takes precedence and disables colors. Automatic output to pipes and files, and all machine-readable target lists, must contain no ANSI escapes.
- Quote directory, interpreter and script paths, including paths expanded from Make variables. Resolve paths relative to the repository or Makefile instead of hard-coding a checkout or mount point. Do not pass full paths containing spaces to Make list functions such as `notdir` or `wildcard`; use a quoted shell operation or a relative lookup instead.
- Verify changed targets from their intended working directories and from a checkout path containing spaces. Use dry runs and stub agents or services for checks; testing help or dispatch must not trigger real sends, publications, deployments or maintenance. Check help both in a terminal and through a pipe.
