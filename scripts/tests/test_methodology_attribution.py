"""Keep source attribution exceptions limited to citation lines."""
import importlib.util
import unittest
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1] / "check_methodology_attribution.py"
SPEC = importlib.util.spec_from_file_location("methodology_attribution", SOURCE)
checker = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(checker)


class AttributionExceptionTests(unittest.TestCase):
    def test_explicit_source_statement_is_allowed(self):
        line = f"**Source and scope.** {checker.AUTHOR_TOKEN}, *Fundamentals of Biostatistics*, section 3.9 supports this claim."
        self.assertTrue(checker.line_is_allowed_source_citation(
            "03_learning/bio_stats/CATEGORICAL_RISK_ROC_REPORTING.md", line))
        self.assertEqual([], checker.text_violations(
            "03_learning/bio_stats/CATEGORICAL_RISK_ROC_REPORTING.md", line))

    def test_bibliography_entry_is_allowed_only_in_registered_guides(self):
        line = f"- {checker.AUTHOR_TOKEN} B. *Fundamentals of Biostatistics*. Consult assigned edition."
        path = "03_learning/bio_stats/SCIENTIFIC_STATISTICAL_REPORTING_STANDARDS.md"
        self.assertTrue(checker.line_is_allowed_source_citation(path, line))
        self.assertEqual([1], checker.text_violations("README.md", line))

    def test_general_prose_and_headings_are_still_checked(self):
        for line in (f"## {checker.AUTHOR_TOKEN}-aligned methods",
                     f"Use {checker.AUTHOR_TOKEN} methods for all cases.",
                     f"**Source and scope.** {checker.AUTHOR_TOKEN} is broadly relevant."):
            with self.subTest(line=line):
                self.assertFalse(checker.line_is_allowed_source_citation(
                    "03_learning/bio_stats/CATEGORICAL_RISK_ROC_REPORTING.md", line))
                self.assertEqual([1], checker.text_violations(
                    "03_learning/bio_stats/CATEGORICAL_RISK_ROC_REPORTING.md", line))


if __name__ == "__main__":
    unittest.main()
