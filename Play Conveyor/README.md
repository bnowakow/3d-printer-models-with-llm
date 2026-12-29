# Play Conveyor (private print workspace)

The 20 downloaded project folders live in `models/`. They and any generated combined 3MF or model images are ignored by Git because the designs are copyrighted. The original copies remain in Downloads.

After downloading more Play Conveyor models from Thangs, ask Claude or Codex to scan Downloads for new models. [The import skill](../shared/skills/import-play-conveyor-downloads/SKILL.md) finds the new zips, unpacks them and updates the catalog, drafts, plate map and this page. `make play-conveyor-scan` only lists what is new, and `make play-conveyor-import` unpacks it. The original zips are never changed.

Run `make play-conveyor-3mf` from the repository root to rebuild the three private draft projects, `Play Conveyor - Part 1.3mf` through `Part 3.3mf`. They contain 81 source-named plates from 27 ready-to-print source files, including fixed and sliding variants. [The plate map](plate-map.md) lists each source. These drafts retain the original source printer presets (mostly P1S, one A1); select your actual printer, Auto Orient, inspect layout, slice every plate and save from Bambu Studio before printing. See [the skill](../shared/skills/create-play-conveyor-3mf/SKILL.md).

Run `make play-conveyor-credits` in a Computer Use capable Codex environment to check the current monthly Play Conveyor credit balance in your signed-in Thangs account. See [the credit-check skill](../shared/skills/check-play-conveyor-credits/SKILL.md).

See the [illustrated model inventory](CATALOG.md) for downloaded and missing files. Run `make play-conveyor` to refresh it from the Downloads extraction.
