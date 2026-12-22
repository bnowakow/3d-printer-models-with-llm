# 3D printer models

| Project | Models and files |
| --- | --- |
| TP-Link TL-MR100 transport case | [Packing guide](tl-mr100/README.md) · [A1 project](tl-mr100/TL-MR100-A1.3mf) · [A1 mini lid](tl-mr100/TL-MR100-lid-A1-mini.3mf) · [Tray](tl-mr100/tray.stl) · [Lid](tl-mr100/lid.stl) |
| LEGO 10781 Techno Trike stand | [Set guide](lego/10781/README.md) · [Preview](lego/10781/10781-trike-stand-preview.png) · [STL](lego/10781/10781-trike-stand.stl) · [3MF](lego/10781/10781-trike-stand.3mf) |
| LEGO 11206 motorcycle stand | [Set guide](lego/11206/README.md) · [Preview](lego/11206/11206-motorcycle-stand-preview.png) · [STL](lego/11206/11206-motorcycle-stand.stl) · [3MF](lego/11206/11206-motorcycle-stand.3mf) |
| ASUS ProArt PA27UCGE accessories | [Mounting guide](asus-pa27ucge-mount/README.md) · [Hub and cable collar](asus-pa27ucge-mount/PA27UCGE-140mm-5-loops-pole-socket.stl) · [Webcam pole](asus-pa27ucge-mount/PA27UCGE-180mm-webcam-pole-clean-hole.stl) · [Bambu Lab A1 project](asus-pa27ucge-mount/PA27UCGE-A1.3mf) |
| Command clothes hooks | [Print and mounting guide](command-clothes-hooks/README.md) · [Profile preview](command-clothes-hooks/profile-preview.svg) · [Bambu Lab A1 project](command-clothes-hooks/command-hooks-A1.3mf) |
| Open-book display | [A1 mini split project and assembly](book-display/README.md) · 35 mm depth: [A1 project](book-display/open-book-ledge-210w-35d-A1.3mf) · [STL](book-display/open-book-ledge-210w-35d.stl) · [source](book-display/open-book-ledge-210w-35d.scad). Deep version: [A1 project](book-display/open-book-480x312-ledge-a1-deep-A1.3mf) · [STL](book-display/open-book-480x312-ledge-a1-deep.stl) · [source](book-display/open-book-480x312-ledge-a1-deep.scad). [Previous prototypes](book-display/previous-prototypes/) |

Run `make lego-set SET_ID=10781` to create or locate a LEGO set folder.

Run `make check-prints` to check that every STL mesh is closed and that every 3MF project follows the layout rules in [AGENTS.md](AGENTS.md) and matches its guide. It needs only Python 3.9 or later, takes under a minute, and never changes a file. To check one project, pass its folder to `python3 shared/utilities/check-print-files.py`.

What each guide states is recorded in [print-expectations.json](shared/utilities/print-expectations.json), next to a quote from the guide. Add an entry for each new 3MF project, and update it when the guide changes. Auto Orient, slicing and support needs still have to be checked in Bambu Studio.
