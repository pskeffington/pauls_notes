"""Regression checks for AC-08. Uses the AC-06 geometry test dependencies."""
import unittest
import xml.etree.ElementTree as ET
from itertools import combinations

import numpy as np

from build_insitu import OUTPUT, SPACES, STUDY, study
from test_duct import polygon


class InSitu(unittest.TestCase):
    def test_restoration(self):
        data = OUTPUT.read_bytes()
        self.assertEqual(data, ET.tostring(study(), encoding="utf-8") + b"\n")
        root = ET.fromstring(data)
        ids = [e.get("id") for e in root.iter() if e.get("id")]
        self.assertEqual(len(ids), len(set(ids)))
        duct = root.find("./*[@id='normal-duct']")
        duct.remove(duct.find("./*[@id='in-situ']"))
        ET.indent(root)
        for original in ET.parse(STUDY).findall("{*}g"):
            self.assertEqual(ET.tostring(original),
                             ET.tostring(root.find(f"./*[@id='{original.get('id')}']")))

    def test_containment(self):
        root = study()
        by_id = {node.get("id"): node for node in root.iter()}
        field = by_id["cribriform"]
        self.assertEqual(field.get("clip-path"), "url(#in-situ-limit)")
        clip = by_id["in-situ-limit"][0]
        self.assertEqual(clip.get("clip-rule"), "evenodd")
        self.assertTrue(clip.get("d").startswith(by_id["lumen"][0].get("d")))
        for cell in by_id["in-situ-lining"]:
            original = by_id["luminal-" + cell.get("id")[-2:]]
            self.assertEqual(original[0].get("d"), cell[0].get("d"))
        lumen = polygon(by_id["lumen"][0])
        cells = field.findall("{*}g")
        self.assertEqual(len(cells), 42)
        cells += [c for name in ("atypia", "expansion") for c in by_id[name]
                  if "base" not in c.get("id")]
        nuclei = []
        for cell in cells:
            group = cell.find("{*}g")
            nucleus = polygon(group[0], group)
            self.assertTrue(polygon(cell[0]).contains_points(nucleus.vertices).all())
            self.assertTrue(lumen.contains_points(nucleus.vertices).all())
            for x, y, r in SPACES:
                self.assertGreater(np.linalg.norm(nucleus.vertices-(x, y), axis=1).min(), r)
            nuclei.append(nucleus)
        for left, right in combinations(nuclei, 2):
            self.assertFalse(left.intersects_path(right))
