"""AC-10 regression checks against the serialized AC-09 artwork."""
from itertools import combinations
from math import dist
import re
import unittest
import xml.etree.ElementTree as ET

from matplotlib.path import Path
import numpy as np
from svgpathtools import parse_path

from build_analysis import OUTPUT, SOURCE, study


class Analysis(unittest.TestCase):
    def setUp(self):
        self.root = ET.parse(OUTPUT).getroot()
        self.duct = self.root.find("./*[@id='normal-duct']")
        self.overlay = self.duct.find("./*[@id='analysis']")

    def test_restore(self):
        self.assertEqual(ET.tostring(study(), encoding="utf-8") + b"\n", OUTPUT.read_bytes())
        ids = [e.get("id") for e in self.root.iter() if e.get("id")]
        self.assertEqual(len(ids), len(set(ids)))
        self.duct.remove(self.overlay)
        ET.indent(self.root)
        self.assertEqual(ET.tostring(self.root, encoding="utf-8") + b"\n", SOURCE.read_bytes())

    def test_offsets(self):
        def vertices(node):
            path = parse_path(node.get("d"))
            self.assertTrue(path.isclosed())
            z = np.concatenate([seg.point(np.arange(12)/12) for seg in path])
            return np.column_stack((z.real, z.imag))

        cells = self.duct.find("./*[@id='invasion']")
        membrane = self.duct.find("./*[@id='basement-membrane']")[0]
        inner = np.vstack([vertices(membrane)] + [vertices(c[0]) for c in cells])
        curves = self.overlay.find("./*[@id='illustrative-contours']")
        self.assertEqual(len(curves), 5)
        for curve in curves:
            outer = vertices(curve)
            self.assertTrue(Path(outer).contains_points(inner).all())
            self.assertTrue((outer > (0, 360)).all() and (outer < (600, 810)).all())
            inner = outer

    def test_links(self):
        nodes = self.overlay.find("./*[@id='nucleus-centers']")
        coords = [(float(n.get("cx")), float(n.get("cy"))) for n in nodes]
        self.assertEqual(len(coords), 12)
        cells = self.duct.find("./*[@id='invasion']")
        for cell, center in zip(cells, coords):
            transform = cell.find("{*}g").get("transform")
            self.assertTrue(transform.startswith("translate(%.2f,%.2f)" % center))
        expected = {(a, b) for a, b in combinations(coords, 2) if dist(a, b) <= 23}
        lines = self.overlay.find("./*[@id='proximity-links']")
        self.assertEqual(len(lines), 2*len(expected))
        for stroke, highlight in zip(lines[::2], lines[1::2]):
            self.assertEqual(stroke.get("d"), highlight.get("d"))
            x, y, u, v = map(float, re.findall(r"[\d.]+", stroke.get("d")))
            expected.remove(((x, y), (u, v)))
        self.assertFalse(expected)
