---
name: import-play-conveyor-downloads
description: Scan ~/Downloads for new Play Conveyor models from thangs.com, unpack them, and update the model catalog, combined 3MF drafts, plate map and README. Use when the user says they downloaded new Play Conveyor models or asks to scan Downloads for new models.
---

Import models by [Play Conveyor](https://thangs.com/designer/Play%20Conveyor) that the user already downloaded. Work from the repository root. Verify mounting generation using the designer version notes and archive contents before importing. Default make commands address legacy files. For confirmed 2027 files use `python3 "Play Conveyor/import-downloads.py" --generation 2027 --archive "exact-download.zip"` for the scan and add `--apply` for import. Do not classify by download date alone. Never download from Thangs, spend credits, or move, change or delete the original zips. The models are copyrighted: never commit or upload meshes, 3MFs, guides or archives. Only the catalog, its small previews and the plate map are tracked.

1. **Scan.** Run `make play-conveyor-scan`. It writes nothing. It uses the download origin that macOS records, so a zip copied from elsewhere without that record is not seen. Read each result:
   - `NEW`: will be imported.
   - `current`: already unpacked with the same contents, including repeat downloads such as `Name (1).zip`.
   - `CHANGED`: the newest zip differs from an unpacked folder. It may be a new version from the designer, or the user may have saved changes in that folder. Show the user which files differ and ask before replacing anything.
   - `UNKNOWN`: from Thangs but not in `Play Conveyor/catalog.tsv`. It may be by another designer. Look for it on the designer page. If it is there, add its exact name and model ID to `catalog.tsv` and scan again. Otherwise leave it and mention it.
   - `FAILED`: damaged or unsafe zip. Report it; do not unpack it by hand.
2. **Stop if nothing is new.** Say so and leave the documentation alone.
3. **Import.** Run `make play-conveyor-import`. It unpacks each new model into `~/Downloads/Play Conveyor/` and `Play Conveyor/models/legacy/` by default, or `Play Conveyor/models/2027/` for the confirmed redesigned generation.
4. **Protect the drafts.** The next step overwrites `Play Conveyor - Part N.3mf`. If any of them is newer than `Play Conveyor/plate-map.md` by more than a few seconds, or is open in Bambu Studio, the user may have edited it: ask first.
5. **Rebuild.** Run `make play-conveyor`, then `make play-conveyor-3mf`. Check that every new model appears under "Downloaded locally" in `CATALOG.md` with a preview, and that each of its ready-to-print 3MFs appears in `plate-map.md`. Look at the new preview images.
6. **Update the counts** in `Play Conveyor/README.md`: project folders, plates, source files and drafts. Take them from the command output, not from the old text.
7. **Check in Bambu Studio.** Follow [create-play-conveyor-3mf](../create-play-conveyor-3mf/SKILL.md) and `AGENTS.md` for the new plates. Do not take over Bambu Studio while the user has a project open in it. If this cannot be done now, say that the new plates are unverified drafts.
8. **Report** the models added, anything `CHANGED`, `UNKNOWN` or `FAILED`, the new totals, and which Bambu Studio checks were really done. Check with `git status` that no private file is about to be tracked. Commit only when the user asked for it.

New imports require an explicit confirmed `--generation legacy` or `--generation 2027`; with 2027, select each verified ZIP using `--archive`. Default make scans are read-only; `make play-conveyor-import` refuses new writes without an explicit generation (run the importer directly after reviewing the scan).
