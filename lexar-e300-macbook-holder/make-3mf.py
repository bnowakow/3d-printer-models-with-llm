#!/usr/bin/env python3
"""Pack the STLs into a Bambu Studio project for the A1 mini, with the magnet pause.

Run make-holder.py first. Uses the packer and print settings of
../samsung-t7-macbook-holder, with another filament. Needs the same packages as make-holder.py.
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pack", ROOT.parent / "samsung-t7-macbook-holder/make-3mf.py")
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)

pack.ROOT = ROOT
pack.PROJECT = "e300-two-part-holder-A1-mini.3mf"
pack.TITLE = "Two-part Lexar E300 holder for MacBook lids"
pack.DESCRIPTION = ("Lexar E300 version of a remix of RedWizard's Samsung T7 External Drive Case with Cable "
                    "Holder, https://makerworld.com/en/models/183816. See README.md for the changes.")
# Plate title, whether it pauses for magnets, and its STLs with their centres (mm).
pack.PLATES = [
    ("Fit test and cable cap", False, [("test-fit.stl", (90, 75)), ("e300-cable-cap.stl", (90, 105))]),
    ("Base and drive holder, 8 magnets", True, [("e300-base.stl", (60, 90)), ("e300-drive-holder.stl", (120, 90))]),
]

# Bambu Studio 02.09.02.65's preset "Bambu PETG Translucent @BBL A1M", in place of the T7's PLA.
FILAMENT = json.loads((ROOT / "filament-petg-translucent.json").read_text())

if __name__ == "__main__":
    pack.pack(**FILAMENT)   # replaces the project, including changes saved from Bambu Studio
