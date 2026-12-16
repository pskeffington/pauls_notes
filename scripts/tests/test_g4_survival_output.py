import importlib.util
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
SPEC = importlib.util.spec_from_file_location(
    "validate_g4_survival_output",
    ROOT / "04_machine_learning/validation/validate_g4_survival_output.py",
)
validator = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(validator)


class KaplanMeierTests(unittest.TestCase):
    def test_step_product_and_left_limit(self):
        rows = [
            {"t": "10", "event": "1"},
            {"t": "20", "event": "1"},
        ]
        self.assertEqual(validator.km_survival(rows, "t", "event", 10), 0.5)
        self.assertEqual(validator.km_survival(rows, "t", "event", 10, left=True), 1.0)

    def test_tied_events_share_pre_event_risk_set(self):
        rows = [
            {"t": "10", "event": "1"},
            {"t": "10", "event": "1"},
            {"t": "20", "event": "0"},
        ]
        self.assertAlmostEqual(validator.km_survival(rows, "t", "event", 10), 1 / 3)


class OutputBoundaryTests(unittest.TestCase):
    def test_repository_directory_is_rejected_before_reading_rows(self):
        with self.assertRaisesRegex(ValueError, "outside the public repository"):
            validator.audit(ROOT)


if __name__ == "__main__":
    unittest.main()
