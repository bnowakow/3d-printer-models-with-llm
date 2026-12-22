"""Tests for check-print-files.py. Run with `make test-check-prints`."""
import importlib.util
import json
import struct
import subprocess
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

SCRIPT = Path(__file__).with_name("check-print-files.py")
spec = importlib.util.spec_from_file_location("check_print_files", SCRIPT)
check = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check)

HOOKS = "command-clothes-hooks/command-hooks-A1.3mf"
CORNERS = [(x, y, z) for x in (0, 10) for y in (0, 10) for z in (0, 10)]
CUBE = [(0, 1, 3), (0, 3, 2), (4, 6, 7), (4, 7, 5), (0, 4, 5), (0, 5, 1),
        (2, 3, 7), (2, 7, 6), (0, 2, 6), (0, 6, 4), (1, 5, 7), (1, 7, 3)]


def write_stl(path, faces):
    data = bytes(80) + struct.pack("<I", len(faces))
    for face in faces:
        data += struct.pack("<12fH", 0, 0, 0, *(c for i in face for c in CORNERS[i]), 0)
    path.write_bytes(data)


def write_project(path, positions, settings=None, override="", plates=1):
    """Write a project holding 10 mm cubes at the given positions."""
    core = "http://schemas.microsoft.com/3dmanufacturing/core/2015/02"
    vertices = "".join(f'<vertex x="{x}" y="{y}" z="{z}"/>' for x, y, z in CORNERS)
    items = "".join(f'<item objectid="1" transform="1 0 0 0 1 0 0 0 1 {x} {y} {z}"/>'
                    for x, y, z in positions)
    config = {
        "printer_model": "Bambu Lab A1", "printable_area": ["0x0", "256x0", "256x256", "0x256"],
        "printable_height": "256", "nozzle_diameter": ["0.4"], "layer_height": "0.2",
        "wall_loops": "2", "enable_support": "0", "filament_type": ["PLA", "PETG"],
    }
    config.update(settings or {})
    with ZipFile(path, "w") as archive:
        archive.writestr("3D/3dmodel.model",
                         f'<model xmlns="{core}"><resources><object id="1"><mesh><vertices>{vertices}'
                         f'</vertices></mesh></object></resources><build>{items}</build></model>')
        archive.writestr("Metadata/project_settings.config", json.dumps(config))
        archive.writestr("Metadata/model_settings.config",
                         f'<config><object id="1"><metadata key="name" value="cube"/>{override}</object>'
                         + "<plate/>" * plates + "</config>")


class CheckPrintFiles(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name)

    def stl(self, faces):
        write_stl(self.folder / "part.stl", faces)
        return check.check_stl(self.folder / "part.stl")

    def layout(self, positions, **options):
        write_project(self.folder / "project.3mf", positions, **options)
        return check.check_3mf(self.folder / "project.3mf", None)[0]

    def compare(self, expect, quote="Four walls, PETG.", **options):
        (self.folder / "README.md").write_text("# Cube\n\nFour walls,\nPETG.\n")
        write_project(self.folder / "project.3mf", [(50, 50, 0)], **options)
        entry = {"guide": "README.md", "statements": [{"quote": quote, "expect": expect}]}
        return check.check_3mf(self.folder / "project.3mf", entry, self.folder)[0]

    def test_closed_mesh(self):
        self.assertEqual(self.stl(CUBE), [])

    def test_missing_triangle(self):
        self.assertEqual(self.stl(CUBE[1:]), ["the mesh is not closed: 3 open edges"])

    def test_flipped_triangle(self):
        self.assertEqual(self.stl([CUBE[0][::-1], *CUBE[1:]]),
                         ["triangles face inconsistent directions at 3 edges"])

    def test_truncated_stl(self):
        path = self.folder / "part.stl"
        write_stl(path, CUBE)
        path.write_bytes(path.read_bytes()[:-20])
        self.assertIn("cannot read the mesh", check.check_stl(path)[0])

    def test_ascii_stl(self):
        path = self.folder / "part.stl"
        path.write_text("solid cube\n" + "".join(
            "facet normal 0 0 0\nouter loop\n"
            + "".join("vertex {} {} {}\n".format(*CORNERS[i]) for i in face)
            + "endloop\nendfacet\n" for face in CUBE[1:]) + "endsolid\n")
        self.assertEqual(check.check_stl(path), ["the mesh is not closed: 3 open edges"])

    def test_good_layout(self):
        self.assertEqual(self.layout([(50, 50, 0), (60, 50, 0)]), [])

    def test_layout_problems(self):
        cases = {
            "starts 1.00 mm above the bed": [(50, 50, 1)],
            "starts 2.00 mm below the bed": [(50, 50, -2)],
            "extends past the edge of the bed": [(250, 50, 0)],
            "is not on any plate": [(50, 50, 0), (900, 50, 0)],
            "the outlines of cube and cube overlap": [(50, 50, 0), (55, 55, 0)],
        }
        for message, positions in cases.items():
            with self.subTest(message):
                problems = self.layout(positions)
                self.assertEqual(len(problems), 1, problems)
                self.assertIn(message, problems[0])

    def test_printer_limits(self):
        self.assertIn("is 10.0 mm high; the printer allows 9 mm",
                      self.layout([(50, 50, 0)], settings={"printable_height": "9"})[0])
        area = {"bed_exclude_area": ["0x0", "18x0", "18x28", "0x28"]}
        self.assertIn("exclusion area", self.layout([(10, 10, 0)], settings=area)[0])
        self.assertEqual(self.layout([(50, 50, 0)], settings=area), [])

    def test_plates_are_found_by_position(self):
        self.assertEqual(self.layout([(50, 50, 0), (357.2, 50, 0)], plates=2), [])
        self.assertEqual(self.layout([(50, 50, 0)], plates=2), ["plate 2 is empty"])

    def test_settings(self):
        self.assertEqual(self.compare({"walls": 2, "filament": "PLA", "supports": False}), [])
        self.assertEqual(self.compare({"walls": 4, "supports": True}),
                         ["walls: project has 2, guide says 4 (README.md:3)",
                          "supports: project has off, guide says on (README.md:3)"])

    def test_object_overrides(self):
        override = '<metadata key="wall_loops" value="4"/><metadata key="extruder" value="2"/>'
        self.assertEqual(self.compare({"walls": 4, "filament": "PETG"}, override=override), [])

    def test_plate_contents(self):
        self.assertEqual(self.compare({"plates": [{"cube": 2}]}),
                         ["plate 1: project has cube; guide says 2 × cube (README.md:3)"])

    def test_guide_changed(self):
        self.assertIn('no longer says "Two walls"', self.compare({"walls": 2}, quote="Two walls")[0])

    def test_hooks_history(self):
        """The hooks project matched its guide in fca463d and stopped matching in a0f6224."""
        entry = json.loads(check.EXPECTATIONS.read_text(encoding="utf-8"))[HOOKS]
        mismatches = ["walls: project has 2, guide says 4", "filament: project has PLA, guide says PETG"]
        for commit, expected in (("fca463d", []), ("a0f6224", mismatches)):
            with self.subTest(commit):
                for name in (HOOKS, entry["guide"]):
                    blob = subprocess.run(["git", "show", f"{commit}:{name}"], cwd=check.ROOT,
                                          capture_output=True)
                    if blob.returncode:
                        self.skipTest(f"commit {commit} is not in this clone")
                    target = self.folder / name
                    target.parent.mkdir(exist_ok=True)
                    target.write_bytes(blob.stdout)
                problems, _ = check.check_3mf(self.folder / HOOKS, entry, self.folder)
                self.assertEqual([p.split(" (")[0] for p in problems], expected)


if __name__ == "__main__":
    unittest.main()
