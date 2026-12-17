"""AC-12C: check the isolated collagen-orientation study without replacing AC-09."""
import unittest
import xml.etree.ElementTree as ET
from hashlib import sha256

from build_invasion import OUTPUT as BASELINE, OPENING as BASELINE_OPENING, SITES as BASELINE_SITES
from build_invasion_tacs import OUTPUT, OPENING, PIN, SITES, study
from build_insitu import OUTPUT as INSITU


class CollagenCandidate(unittest.TestCase):
    def setUp(self):
        self.root = study()
        self.duct = self.root.find("./*[@id='normal-duct']")
        self.stroma = self.duct.find("./*[@id='stroma']")
        self.response = self.stroma.find("./*[@id='periductal-response']")

    def test_pinned_source_and_focal_geometry(self):
        self.assertEqual(sha256(INSITU.read_bytes()).hexdigest(), PIN)
        self.assertEqual(OPENING, BASELINE_OPENING)
        self.assertEqual(SITES, BASELINE_SITES)
        self.assertEqual(len(self.duct.find("./*[@id='invasion']")), 12)
        self.assertEqual(
            self.root.find(".//*[@id='focal-opening']")[0].get("d"),
            ET.parse(BASELINE).find(".//*[@id='focal-opening']")[0].get("d"),
        )

    def test_editable_orientation_sectors(self):
        expected = {"tacs-1": 14, "tacs-2": 8, "tacs-3": 10}
        for name, count in expected.items():
            sector = self.response.find(f"./*[@id='{name}']")
            self.assertIsNotNone(sector, name)
            self.assertEqual(len(sector), count)
            self.assertTrue(all(node.tag.endswith("path") for node in sector))
            self.assertTrue(all(node.get("fill") == "none" for node in sector))
        identifiers = [node.get("id") for node in self.root.iter() if node.get("id")]
        self.assertEqual(len(identifiers), len(set(identifiers)))

    def test_no_unreviewed_candidate_replaces_existing_source(self):
        self.assertNotEqual(
            ET.tostring(self.root, encoding="utf-8"),
            BASELINE.read_bytes().rstrip(b"\n"),
        )
        # Generated candidate is optional until the proof-build step has run.
        if OUTPUT.exists():
            self.assertEqual(
                OUTPUT.read_bytes(),
                ET.tostring(self.root, encoding="utf-8") + b"\n",
                "Regenerate the candidate with build_invasion_tacs.py",
            )


if __name__ == "__main__":
    unittest.main()
