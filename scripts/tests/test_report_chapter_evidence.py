import json
import tempfile
import unittest
from pathlib import Path

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import report_chapter_evidence as report


class HeadingTests(unittest.TestCase):
    def test_headings_skip_code_fences(self):
        self.assertEqual(report.headings("## Visible\n```md\n## Hidden\n```\n### Also visible\n"), ["Visible", "Also visible"])

    def test_exercise_regex_is_candidate_not_completion_claim(self):
        self.assertTrue(report.EXERCISE.search("Research exercises with answer guidance"))
        self.assertIsNone(report.EXERCISE.search("Primary sources"))


class ReportTests(unittest.TestCase):
    def test_current_manifest_report_is_complete_and_never_promotes_status(self):
        result = report.inspect()
        self.assertEqual(result["summary"]["chapters_in_scope"], 8)
        self.assertEqual(result["summary"]["chapters_with_manuscripts"], 8)
        self.assertEqual(result["summary"]["chapters_with_all_h2_h3_mapped"], 8)
        self.assertEqual(result["summary"]["chapters_with_manifested_labs"], 4)
        self.assertEqual(result["summary"]["chapters_with_manifested_tests"], 4)
        self.assertEqual({c["status"] for c in result["chapters"]}, {"draft"})
        self.assertTrue(all(not c["unmapped_sections"] and not c["stale_citation_mappings"] for c in result["chapters"]))

    def test_report_does_not_infer_missing_chapter_as_complete(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "oncology/evidence").mkdir(parents=True)
            (root / "oncology/chapters").mkdir(parents=True)
            (root / "oncology/book-manifest.json").write_text(json.dumps({"parts": [{"chapters": [{"id":"CO-01","status":"draft","chapter_path":"oncology/chapters/missing.md"}]}]}))
            (root / "oncology/evidence/section-citations.json").write_text(json.dumps({"documents": []}))
            result = report.inspect(root)
            self.assertFalse(result["chapters"][0]["chapter_exists"])
            self.assertEqual(result["summary"]["chapters_with_manuscripts"], 0)
            self.assertEqual(result["chapters"][0]["status"], "draft")

    def test_duplicate_heading_cannot_be_counted_as_complete_mapping(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            chapter = root / "oncology/chapters/chapter.md"
            chapter.parent.mkdir(parents=True)
            chapter.write_text("## Repeated\nText\n### Repeated\nMore text\n")
            (root / "oncology/evidence").mkdir()
            (root / "oncology/book-manifest.json").write_text(json.dumps({"parts": [{"chapters": [{"id":"CO-01","status":"draft","chapter_path":"oncology/chapters/chapter.md"}]}]}))
            (root / "oncology/evidence/section-citations.json").write_text(json.dumps({"documents": [{"path":"oncology/chapters/chapter.md","citations":{"Repeated":["SRC-01"]}}]}))
            result = report.inspect(root)
            self.assertEqual(result["chapters"][0]["duplicate_headings"], ["Repeated"])
            self.assertEqual(result["summary"]["chapters_with_all_h2_h3_mapped"], 0)

    def test_artifact_inventory_rejects_paths_outside_expected_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            allowed = root / "oncology/examples"
            allowed.mkdir(parents=True)
            outside = root / "outside.py"
            outside.write_text("pass\n")
            existing, invalid = report.inspect_artifact_paths(root, ["../outside.py"], "oncology/examples", {".py"})
            self.assertEqual(existing, [])
            self.assertEqual(invalid, ["../outside.py"])


if __name__ == "__main__":
    unittest.main()
