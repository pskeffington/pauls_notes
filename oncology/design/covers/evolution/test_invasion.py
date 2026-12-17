"""AC-09 checks on the serialized vector geometry and prior frame."""
import re
import unittest
from itertools import combinations
import xml.etree.ElementTree as ET

from build_invasion import OUTPUT, SOURCE, study
from test_duct import polygon


class Invasion(unittest.TestCase):
    def setUp(self):
        self.root = study()
        self.ids = {e.get("id"): e for e in self.root.iter() if e.get("id")}

    def test_preservation(self):
        data = OUTPUT.read_bytes()
        self.assertEqual(data, ET.tostring(self.root, encoding="utf-8") + b"\n")
        self.assertEqual(len(self.ids), len(self.root.findall(".//*[@id]")))
        for ref in re.findall(r"url\(#([^)]+)\)", data.decode()):
            self.assertIn(ref, self.ids)
        for node in ET.parse(SOURCE).iter():
            key = node.get("id")
            if key in ("normal-duct", "stroma", "fibroblasts", "resident-immune", None):
                continue
            current = self.ids[key]
            if key in ("myoepithelium", "basement-membrane"):
                self.assertEqual(current.attrib.pop("clip-path"), "url(#focal-opening)")
            current.tail = node.tail
            self.assertEqual(ET.tostring(node), ET.tostring(current), key)

    def test_breach(self):
        membrane = polygon(self.ids["basement-membrane"][0])
        clip = self.ids["focal-opening"][0]
        self.assertEqual(clip.get("clip-rule"), "evenodd")
        self.assertTrue(clip.get("d").startswith("M0,0H600V900H0Z "))
        cut = ET.Element(clip.tag, d=clip.get("d").split("Z ", 1)[1])
        aperture = polygon(cut)
        removed = aperture.contains_points(membrane.vertices)
        self.assertEqual(int((removed[1:] != removed[:-1]).sum()), 2)
        self.assertLess(removed.mean(), .06)
        for cell in self.ids["myoepithelium"].findall("{*}g"):
            g = cell.find("{*}g")
            hidden = aperture.contains_points(polygon(g[0], g).vertices)
            self.assertEqual(hidden.all() if cell.get("id") == "myo-03" else not hidden.any(), True)
        lining = [polygon(c[0]) for c in self.ids["in-situ-lining"]]
        boxes = [p.get_extents() for p in lining]
        bodies = []
        for i, cell in enumerate(self.ids["invasion"]):
            body = polygon(cell[0])
            group = cell.find("{*}g")
            nucleus = polygon(group[0], group)
            self.assertTrue(body.contains_points(nucleus.vertices).all(), i)
            self.assertEqual(membrane.contains_point(nucleus.vertices.mean(axis=0)), i < 2)
            box = body.get_extents()
            for p, bounds in zip(lining, boxes):
                if bounds.overlaps(box):
                    self.assertFalse(p.intersects_path(body), i)
            self.assertFalse(body.contains_points(membrane.vertices[~removed]).any(), i)
            bodies.append(body)
        self.assertEqual(len(bodies), 12)
        for a, b in combinations(bodies, 2):
            self.assertFalse(a.intersects_path(b))
