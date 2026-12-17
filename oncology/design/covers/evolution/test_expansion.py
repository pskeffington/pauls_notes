"""AC-07 regression checks using the AC-06 path sampler."""
import unittest
import xml.etree.ElementTree as ET
from itertools import combinations

from build_expansion import OUTPUT, STUDY, study
from test_duct import polygon


class Expansion(unittest.TestCase):
    def test_restoration(self):
        data = STUDY.read_bytes()
        self.assertEqual(data, ET.tostring(study(), encoding="utf-8") + b"\n")
        root = ET.fromstring(data)
        ids = [e.get("id") for e in root.iter() if e.get("id")]
        self.assertEqual(len(ids), len(set(ids)))
        duct = root.find("./*[@id='normal-duct']")
        self.assertEqual([g.get("id") for g in duct[-2:]], ["atypia", "expansion"])
        del duct[-2:]
        master = ET.parse(OUTPUT).getroot()
        ET.indent(root)
        for g in master.findall("{*}g"):
            current = root.find(f"./*[@id='{g.get('id')}']")
            self.assertEqual(ET.tostring(g), ET.tostring(current))

    def test_focus(self):
        duct = study().find("./*[@id='normal-duct']")
        lumen = polygon(duct.find("./*[@id='lumen']")[0])
        bodies = {}
        for stage, expected in zip(duct[-2:], [8, 23]):
            self.assertEqual(len(stage), expected)
            for cell in stage:
                key = cell.get("id")
                body = bodies[key] = polygon(cell[0])
                group = cell.find("{*}g")
                nucleus = polygon(group[0], group)
                self.assertTrue(body.contains_points(nucleus.vertices).all(), key)
                if "base" in key:
                    original = duct.find(f".//*[@id='luminal-{key[-2:]}']")
                    self.assertEqual(original[0].get("d"), cell[0].get("d"))
                else:
                    self.assertTrue(lumen.contains_points(body.vertices).all(), key)
        for i in range(1, 33):
            if i not in range(23, 27):
                key = f"luminal-{i:02}"
                bodies[key] = polygon(duct.find(f".//*[@id='{key}']")[0])
        boxes = {key: body.get_extents() for key, body in bodies.items()}
        for a, b in combinations(bodies, 2):
            if boxes[a].overlaps(boxes[b]):
                self.assertFalse(bodies[a].intersects_path(bodies[b]), (a, b))
