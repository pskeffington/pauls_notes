"""AC-06 SVG regression tests. Geometry checks sample the emitted vector paths."""
import re
import unittest
import xml.etree.ElementTree as ET
from itertools import combinations

from matplotlib.path import Path
import numpy as np
from svgpathtools import parse_path

from build_duct import INK, MASTER, OUTPUT, build


def polygon(element, parent=None):
    """Sample the paths and ellipse transforms used by the duct generator."""
    if element.tag.endswith("}path"):
        curve = parse_path(element.get("d"))
        if not curve.isclosed():
            raise ValueError("Open cell or boundary")
        t = np.arange(100) / 100
        points = np.concatenate([segment.point(t) for segment in curve])
    else:
        t = np.arange(360) * np.pi / 180
        a, b = (float(element.get(key, element.get("r"))) for key in ("rx", "ry"))
        x, y = (float(element.get(key, "0")) for key in ("cx", "cy"))
        points = (x + a*np.cos(t)) + 1j*(y + b*np.sin(t))
    for node in (element, parent):
        if node is None or "transform" not in node.attrib:
            continue
        transform = node.get("transform")
        match = re.fullmatch(r"(?:translate\(([-.\d]+),([-.\d]+)\) )?rotate\(([-.\d]+)\)", transform)
        if not match:
            raise ValueError(transform)
        x, y, angle = map(float, match.groups("0"))
        points = points*np.exp(1j*np.radians(angle)) + complex(x, y)
    points = np.append(points, points[0])
    return Path(np.column_stack((points.real, points.imag)), closed=True)


class DuctStudy(unittest.TestCase):
    def setUp(self):
        self.source = OUTPUT.read_bytes()
        self.root = ET.fromstring(self.source)
        self.ids = {node.get("id"): node for node in self.root.iter() if "id" in node.attrib}

    def test_master(self):
        self.assertEqual(build(), self.source)
        master = ET.parse(MASTER).getroot()
        self.assertEqual(self.root.attrib, master.attrib)
        for name in "Ground light applied computational oncology Subtitle Author guides".split():
            original = master.find(f"./*[@id='{name}']")
            self.assertEqual(ET.tostring(original).strip(), ET.tostring(self.ids[name]).strip())

    def test_static_layers(self):
        self.assertEqual(len(self.ids), len(self.root.findall(".//*[@id]")))
        self.assertNotRegex(self.source, rb"(?i)<!DOCTYPE|<(?:script|foreignObject|image|animate)|"
                                         rb"[\s:]href=|\son\w+=|url\((?!#)")
        for ref in re.findall(r"url\(#([^)]+)\)", self.source.decode()):
            self.assertIn(ref, self.ids)
        layers = "stroma lumen luminal-epithelium myoepithelium basement-membrane".split()
        self.assertEqual([child.get("id") for child in self.ids["normal-duct"]], layers)
        for key in layers + ["normal-duct", "collagen", "fibroblasts", "resident-immune"]:
            self.assertEqual(self.ids[key].get(f"{{{INK}}}groupmode"), "layer")

    def test_geometry(self):
        membrane = polygon(self.ids["basement-membrane"][0])
        lumen = polygon(self.ids["lumen"][0])
        self.assertTrue(membrane.contains_points(lumen.vertices).all())
        cells = {}
        counts = {"luminal-epithelium": 32, "myoepithelium": 24, "fibroblasts": 12, "resident-immune": 8}
        for name, count in counts.items():
            bodies = self.ids[name].findall("{*}g")
            self.assertEqual(len(bodies), count)
            for i, cell in enumerate(bodies):
                key = cell.get("id", f"{name}-{i}")
                body = cells[key] = polygon(cell[0], cell)
                inside = membrane.contains_points(body.vertices)
                if name in ("luminal-epithelium", "myoepithelium"):
                    group = cell.find("{*}g")
                    nucleus = polygon(group[0], group)
                    self.assertTrue(inside.all(), key)
                    self.assertFalse(lumen.contains_points(nucleus.vertices).any(), key)
                else:
                    nucleus = polygon(cell[1], cell)
                    self.assertFalse(inside.any(), key)
                self.assertTrue(body.contains_points(nucleus.vertices).all(), key)
        boxes = {key: path.get_extents() for key, path in cells.items()}
        for a, b in combinations(cells, 2):
            if boxes[a].overlaps(boxes[b]):
                for left, right in ((a, b), (b, a)):
                    inside = cells[left].contains_points(cells[right].vertices)
                    self.assertFalse(inside.any(), (left, right))


if __name__ == "__main__":
    unittest.main()
