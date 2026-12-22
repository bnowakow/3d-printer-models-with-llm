#!/usr/bin/env python3
"""Check the repository's print files. Reads files only; never changes them.

1. Every STL is a closed mesh with consistently facing triangles.
2. Every 3MF project follows the layout rules in AGENTS.md: parts rest on the
   bed, fit the printer, stay out of exclusion areas and do not overlap, and no
   plate is empty.
3. Every 3MF project matches what its guide states. print-expectations.json
   records each statement as a quote from the guide and the settings it implies.
   A quote that is no longer in the guide is reported, so the two cannot drift.

Auto Orient, slicing and the need for supports still have to be checked in
Bambu Studio.

Usage: check-print-files.py [STL or 3MF file or folder ...]
Exit status: 0 no problems, 1 problems found, 2 bad arguments.
"""
from __future__ import annotations

import argparse
import json
import re
import struct
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from math import ceil, floor, sqrt
from pathlib import Path
from xml.etree import ElementTree as ET
from zipfile import BadZipFile, ZipFile

ROOT = Path(__file__).resolve().parents[2]
EXPECTATIONS = Path(__file__).with_name("print-expectations.json")
CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PRODUCTION = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}"
TOLERANCE = 0.05  # mm
PLATE_STRIDE = 1.2  # Bambu Studio spaces plates one fifth of a bed apart.

# Expectation name -> Bambu Studio setting that an object or part can override.
SETTINGS = {
    "layer_height_mm": "layer_height",
    "walls": "wall_loops",
    "infill": "sparse_infill_density",
    "infill_pattern": "sparse_infill_pattern",
    "supports": "enable_support",
}
EXPECTATION_NAMES = {*SETTINGS, "printer", "nozzle_mm", "filament", "plates"}


# --- STL meshes ---------------------------------------------------------------

def read_stl(path):
    """Return triangles as tuples of three (x, y, z) points."""
    data = path.read_bytes()
    if len(data) >= 84 and len(data) == 84 + 50 * struct.unpack_from("<I", data, 80)[0]:
        return [(t[0:3], t[3:6], t[6:9]) for t in struct.iter_unpack("<12x9f2x", data[84:])]
    if not data.lstrip().startswith(b"solid"):
        raise ValueError("not a complete STL file")
    number = rb"\s+(\S+)"
    points = [tuple(map(float, m)) for m in re.findall(rb"\bvertex" + number * 3, data)]
    if len(points) % 3:
        raise ValueError("not a complete STL file")
    return list(zip(points[0::3], points[1::3], points[2::3]))


def mesh_problems(triangles):
    if not triangles:
        return ["the mesh has no triangles"]
    directed = Counter()
    for a, b, c in triangles:
        if a != b and b != c and c != a:
            directed.update(((a, b), (b, c), (c, a)))
    open_edges = flipped_edges = 0
    for (a, b), count in directed.items():
        reverse = directed.get((b, a), 0)
        if count == reverse or (reverse and a > b):
            continue  # Balanced, or counted from the other direction.
        if (count + reverse) % 2:
            open_edges += 1
        else:
            flipped_edges += 1
    problems = []
    if open_edges:
        problems.append(f"the mesh is not closed: {open_edges} open edges")
    if flipped_edges:
        problems.append(f"triangles face inconsistent directions at {flipped_edges} edges")
    return problems


# --- 3MF projects -------------------------------------------------------------

def metadata(element):
    return {m.get("key"): m.get("value") for m in element.findall("metadata") if m.get("key")}


def parse_transform(text):
    return tuple(map(float, text.split())) if text else (1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)


def apply_transform(m, points):
    return {(x * m[0] + y * m[3] + z * m[6] + m[9],
             x * m[1] + y * m[4] + z * m[7] + m[10],
             x * m[2] + y * m[5] + z * m[8] + m[11]) for x, y, z in points}


def convex_hull(points):
    points = sorted(set(points))

    def half(ordered):
        chain = []
        for p in ordered:
            while len(chain) > 1 and (
                (chain[-1][0] - chain[-2][0]) * (p[1] - chain[-2][1])
                <= (chain[-1][1] - chain[-2][1]) * (p[0] - chain[-2][0])
            ):
                chain.pop()
            chain.append(p)
        return chain[:-1]

    return half(points) + half(points[::-1]) if len(points) > 2 else points


def polygons_overlap(first, second):
    """Separating-axis test for convex polygons; touching is not overlapping."""
    for polygon in (first, second):
        for (x1, y1), (x2, y2) in zip(polygon, polygon[1:] + polygon[:1]):
            length = sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)
            if not length:
                continue
            nx, ny = (y2 - y1) / length, (x1 - x2) / length
            a = [x * nx + y * ny for x, y in first]
            b = [x * nx + y * ny for x, y in second]
            if max(a) <= min(b) + TOLERANCE or max(b) <= min(a) + TOLERANCE:
                return False
    return True


class Part:
    """One printed copy of an object, in the project's coordinates."""

    def __init__(self, object_id, name, points):
        self.object_id, self.name = object_id, name
        self.low = tuple(min(p[i] for p in points) for i in range(3))
        self.high = tuple(max(p[i] for p in points) for i in range(3))
        self.footprint = convex_hull((x, y) for x, y, _ in points)
        self.plate = None


class Project:
    """A 3MF saved with Bambu Studio settings."""

    def __init__(self, archive):
        self.archive = archive
        self.settings = json.loads(archive.read("Metadata/project_settings.config"))
        config = ET.fromstring(archive.read("Metadata/model_settings.config"))
        self.objects = {o.get("id"): o for o in config.findall("object")}
        self.plate_count = len(config.findall("plate"))
        self.models = {}
        self.parts = self.read_parts()
        bed = [tuple(map(float, p.split("x"))) for p in self.settings["printable_area"]]
        self.bed_low = tuple(min(p[i] for p in bed) for i in (0, 1))
        self.bed_high = tuple(max(p[i] for p in bed) for i in (0, 1))
        self.assign_plates()

    def model(self, name):
        if name not in self.models:
            root = ET.fromstring(self.archive.read(name))
            self.models[name] = {o.get("id"): o for o in root.iter(CORE + "object")}, root
        return self.models[name]

    def points(self, model_name, object_id, skipped=()):
        element = self.model(model_name)[0][object_id]
        result = {tuple(float(v.get(axis)) for axis in "xyz") for v in element.iter(CORE + "vertex")}
        for component in element.iter(CORE + "component"):
            if component.get("objectid") in skipped:
                continue
            target = component.get(PRODUCTION + "path", model_name).lstrip("/")
            child = self.points(target, component.get("objectid"))
            result |= apply_transform(parse_transform(component.get("transform")), child)
        return result

    def read_parts(self):
        main = "3D/3dmodel.model"
        parts = []
        for item in self.model(main)[1].iter(CORE + "item"):
            if item.get("printable") == "0":
                continue
            object_id = item.get("objectid")
            config = self.objects.get(object_id)
            name, modifiers = f"object {object_id}", set()
            if config is not None:
                name = metadata(config).get("name", name)
                modifiers = {p.get("id") for p in config.findall("part")
                             if p.get("subtype", "normal_part") != "normal_part"}
            points = self.points(main, object_id, modifiers)
            if points:
                transform = parse_transform(item.get("transform"))
                parts.append(Part(object_id, name, apply_transform(transform, points)))
        return parts

    def assign_plates(self):
        """Place parts by position: Bambu Studio lays plates out in a square grid."""
        columns = ceil(sqrt(self.plate_count))
        for part in self.parts:
            cell = []
            for i in (0, 1):
                size = self.bed_high[i] - self.bed_low[i]
                centre = (part.low[i] + part.high[i]) / 2 - self.bed_low[i]
                cell.append(floor((centre / size + (PLATE_STRIDE - 1) / 2) / PLATE_STRIDE))
            column, row = cell[0], -cell[1]
            number = row * columns + column + 1
            if 0 <= column < columns and row >= 0 and number <= self.plate_count:
                part.plate = number
                part.offset = tuple(cell[i] * PLATE_STRIDE * (self.bed_high[i] - self.bed_low[i])
                                    for i in (0, 1))

    def on_plate(self, number):
        return [p for p in self.parts if p.plate == number]

    def values(self, key):
        """Values of a print setting across all printed parts, with overrides."""
        found = set()
        for object_id in {p.object_id for p in self.parts}:
            default = self.settings.get(key)
            config = self.objects.get(object_id)
            if config is None:
                found.add(default)
                continue
            default = metadata(config).get(key, default)
            bodies = [p for p in config.findall("part")
                      if p.get("subtype", "normal_part") == "normal_part"]
            found.update([metadata(p).get(key, default) for p in bodies] or [default])
        return found

    def filaments(self):
        types = self.settings["filament_type"]
        return {types[max(int(slot or 1), 1) - 1] for slot in self.values("extruder")}

    def exclusion_areas(self):
        points = [tuple(map(float, p.split("x")))
                  for p in self.settings.get("bed_exclude_area") or [] if "x" in p]
        areas = [points[i:i + 4] for i in range(0, len(points), 4)]
        return [a for a in areas if len(convex_hull(a)) > 2]


def layout_problems(project):
    problems = []
    height = float(project.settings["printable_height"])
    for part in project.parts:
        if part.plate is None:
            problems.append(f"{part.name} is not on any plate")
            continue
        where = f"plate {part.plate}: {part.name}"
        if abs(part.low[2]) > TOLERANCE:
            side = "above" if part.low[2] > 0 else "below"
            problems.append(f"{where} starts {abs(part.low[2]):.2f} mm {side} the bed")
        if part.high[2] > height + TOLERANCE:
            problems.append(f"{where} is {part.high[2]:.1f} mm high; the printer allows {height:g} mm")
        if any(part.low[i] - part.offset[i] < project.bed_low[i] - TOLERANCE
               or part.high[i] - part.offset[i] > project.bed_high[i] + TOLERANCE for i in (0, 1)):
            problems.append(f"{where} extends past the edge of the bed")
        local = [(x - part.offset[0], y - part.offset[1]) for x, y in part.footprint]
        if any(polygons_overlap(local, convex_hull(a)) for a in project.exclusion_areas()):
            problems.append(f"{where} enters a printer exclusion area")
    for number in range(1, project.plate_count + 1):
        parts = project.on_plate(number)
        if not parts:
            problems.append(f"plate {number} is empty")
        for i, first in enumerate(parts):
            for second in parts[i + 1:]:
                if polygons_overlap(first.footprint, second.footprint):
                    problems.append(f"plate {number}: the outlines of {first.name} "
                                    f"and {second.name} overlap")
    return problems


# --- Guides -------------------------------------------------------------------

def same(actual, expected):
    try:
        return abs(float(str(actual).rstrip("%")) - float(str(expected).rstrip("%"))) < 1e-6
    except ValueError:
        return str(actual).casefold() == str(expected).casefold()


def shown(name, value):
    if name == "supports":
        return "on" if str(value) in ("1", "True") else "off"
    return str(value)


def describe(parts):
    return ", ".join(f"{count} × {name}" if count > 1 else name
                     for name, count in sorted(parts.items())) or "nothing"


def expectation_problems(project, expected):
    """Compare a project with one guide statement."""
    unknown = set(expected) - EXPECTATION_NAMES
    if unknown:
        raise ValueError(f"unknown names in {EXPECTATIONS.name}: {', '.join(sorted(unknown))}")
    problems = []
    for name, wanted in expected.items():
        if name == "plates":
            if len(wanted) != project.plate_count:
                problems.append(f"plates: project has {project.plate_count}, guide says {len(wanted)}")
            for number, contents in enumerate(wanted, 1):
                actual = Counter(p.name for p in project.on_plate(number))
                if actual != Counter(contents):
                    problems.append(f"plate {number}: project has {describe(actual)}; "
                                    f"guide says {describe(contents)}")
            continue
        if name == "printer":
            actual = {project.settings.get("printer_model")}
        elif name == "nozzle_mm":
            actual = set(project.settings["nozzle_diameter"])
        elif name == "filament":
            actual = project.filaments()
        else:
            actual = project.values(SETTINGS[name])
        if name == "supports":
            wanted = int(wanted)
        if not all(same(value, wanted) for value in actual):
            values = " and ".join(sorted(shown(name, v) for v in actual))
            label = name.replace("_mm", " (mm)").replace("_", " ")
            problems.append(f"{label}: project has {values}, guide says {shown(name, wanted)}")
    return problems


def find_quote(guide, quote):
    """Return the guide's line number for a quote, ignoring line wrapping."""
    text = guide.read_text(encoding="utf-8")
    match = re.search(r"\s+".join(map(re.escape, quote.split())), text)
    return text.count("\n", 0, match.start()) + 1 if match else None


def guide_problems(project, entry, root):
    problems = []
    for statement in entry["statements"]:
        guide = root / entry["guide"]
        line = find_quote(guide, statement["quote"]) if guide.is_file() else None
        if line is None:
            problems.append(f"{entry['guide']} no longer says \"{statement['quote']}\"; "
                            f"update {EXPECTATIONS.name}")
            continue
        problems += [f"{p} ({entry['guide']}:{line})"
                     for p in expectation_problems(project, statement["expect"])]
    return problems


# --- Command line -------------------------------------------------------------

def check_stl(path):
    try:
        return mesh_problems(read_stl(path))
    except (ValueError, struct.error) as error:
        return [f"cannot read the mesh: {error}"]


def check_3mf(path, entry, root=ROOT):
    """Return (problems, note); the note says why guide settings were not compared."""
    try:
        with ZipFile(path) as archive:
            if "Metadata/project_settings.config" not in archive.namelist():
                if entry and entry.get("statements"):
                    return ["the guide states print settings, but the file contains none"], None
                return [], "mesh only, no print settings inside"
            project = Project(archive)
    except (BadZipFile, KeyError, ValueError, ET.ParseError) as error:
        return [f"cannot read the project: {type(error).__name__}: {error}"], None
    problems = layout_problems(project)
    if entry is None:
        return problems, f"no entry in {EXPECTATIONS.name}"
    if not entry.get("statements"):
        return problems, entry["reason"]
    return problems + guide_problems(project, entry, root), None


def check_file(path, entry):
    return (check_stl(path), None) if path.suffix.lower() == ".stl" else check_3mf(path, entry)


def find_files(arguments):
    files = set()
    for path in arguments:
        if path.is_dir():
            files.update(p for p in path.rglob("*") if p.suffix.lower() in (".stl", ".3mf")
                         and ".git" not in p.parts)
        elif path.is_file() and path.suffix.lower() in (".stl", ".3mf"):
            files.add(path)
        else:
            raise ValueError(f"not an STL file, 3MF file or folder: {path}")
    return sorted(files)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("paths", nargs="*", type=Path, help="files or folders; default: whole repository")
    arguments = parser.parse_args()
    try:
        files = find_files([p.resolve() for p in arguments.paths] or [ROOT])
    except ValueError as error:
        parser.error(str(error))
    expectations = json.loads(EXPECTATIONS.read_text(encoding="utf-8"))
    names = [p.relative_to(ROOT).as_posix() if ROOT in p.parents else str(p) for p in files]
    problems, notes, compared = {}, {}, 0
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(check_file, files, map(expectations.get, names)))
    for path, name, (found, note) in zip(files, names, results):
        if note:
            notes.setdefault(note, []).append(name)
        elif path.suffix.lower() == ".3mf":
            compared += 1
        if found:
            problems[name] = found
    if not arguments.paths:
        for name in expectations:
            if not (ROOT / name).is_file():
                problems[name] = [f"listed in {EXPECTATIONS.name}, but the file does not exist"]

    if notes:
        print("NOT COMPARED WITH A GUIDE")
        for note, names in notes.items():
            print(f"\n  {note}:")
            for name in names:
                print(f"    {name}")
        print()
    if problems:
        print("PROBLEMS")
        for name, found in problems.items():
            print(f"\n  {name}")
            for problem in found:
                print(f"    - {problem}")
        print()
    stl = sum(p.suffix.lower() == ".stl" for p in files)
    print(f"Checked {stl} STL and {len(files) - stl} 3MF files; compared {compared} with a guide.")
    count = sum(map(len, problems.values()))
    print(f"{count} problem{'s' if count != 1 else ''} in {len(problems)} "
          f"file{'s' if len(problems) != 1 else ''}." if problems else "No problems found.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
