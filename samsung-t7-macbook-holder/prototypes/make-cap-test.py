#!/usr/bin/env python3
"""Build the cable cap fit test: four tighter versions of RedWizard's cap.

Output: cap-fit-2.stl to cap-fit-4.stl, and one Bambu Studio project
with caps 1 to 4. Cap 1 is now the standard cap, ../t7-cable-cap.stl.
"""
import importlib.util
from pathlib import Path

import trimesh

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("pack", HERE.parent / "make-3mf.py")
pack = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pack)
holder = pack.holder

# Number: extra plug size on every side (mm), and height of the crush ribs on top of that.
CAPS = {1: (0.15, 0), 2: (0.30, 0), 3: (0.45, 0), 4: (0.15, 0.40)}

if __name__ == "__main__":
    original = holder.holder_part()[1]
    for n, (extra, ribs) in CAPS.items():
        holder.tighter_cap(original, extra, ribs, n).export(HERE / f"cap-fit-{n}.stl")
        m = trimesh.load(HERE / f"cap-fit-{n}.stl")
        s = m.section(plane_origin=[0, 0, 4], plane_normal=[0, 0, 1]).bounds
        print(n, "closed" if m.is_watertight else "OPEN", "plug", (s[1] - s[0])[:2].round(2))
    pack.ROOT = HERE
    pack.PROJECT = "t7-cap-fit-test-A1-mini.3mf"
    pack.PLATES = [("Cable cap fit test, 1 to 4 dots", False,
                    [(f"cap-fit-{n}.stl", (90, 36 + 27 * n - 13.5)) for n in CAPS])]
    pack.pack(enable_support="0")   # the caps need none
    (HERE / "cap-fit-1.stl").unlink()   # the same as ../t7-cable-cap.stl
