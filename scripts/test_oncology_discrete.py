"""CO-08 numeric references and invalid-input tests (synthetic values only)."""
import importlib.util
import math
from pathlib import Path
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "oncology/examples/oncology_discrete.py"
SPEC = importlib.util.spec_from_file_location("oncology_discrete", SOURCE)
lab = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(lab)


class DiscreteDistributionTests(unittest.TestCase):
    def test_binomial_independent_reference_values(self):
        result = lab.fixture()["binomial"]
        self.assertAlmostEqual(result["point_k36"], 0.016376855419366523, delta=1e-13)
        self.assertAlmostEqual(result["range_30_36"], 0.3341375125736392, delta=1e-13)
        self.assertAlmostEqual(result["tail_ge36"], 0.04106885425072182, delta=1e-13)
        self.assertEqual(result["mean"], 28.0)
        self.assertAlmostEqual(result["variance"], 18.2)
        self.assertAlmostEqual(
            result["point_k36"],
            math.comb(80, 36) * 0.35**36 * 0.65**44,
            delta=1e-13,
        )

    def test_hypergeometric_finite_population_reference_values(self):
        result = lab.fixture()["hypergeometric"]
        self.assertAlmostEqual(result["point_k2"], 0.19722479185938946, delta=1e-13)
        self.assertAlmostEqual(result["tail_ge2"], 0.24162371701687152, delta=1e-13)
        self.assertAlmostEqual(result["mean"], 0.96)
        self.assertAlmostEqual(result["variance"], 0.7241142857142857)
        exact = math.comb(8, 2) * math.comb(42, 4) / math.comb(50, 6)
        self.assertAlmostEqual(result["point_k2"], exact, delta=1e-13)
        exact_tail = math.fsum(
            math.comb(8, k) * math.comb(42, 6 - k) / math.comb(50, 6)
            for k in range(2, 7)
        )
        self.assertAlmostEqual(result["tail_ge2"], exact_tail, delta=1e-13)

    def test_poisson_exposure_reference_values_and_inclusive_tail(self):
        result = lab.fixture()["poisson"]
        self.assertAlmostEqual(result["point_k10"], 0.09926153383153544, delta=1e-13)
        self.assertAlmostEqual(result["range_7_10"], 0.5025115150221489, delta=1e-13)
        self.assertAlmostEqual(result["tail_ge10"], 0.28337574127298903, delta=1e-13)
        self.assertEqual(result["mean"], result["variance"])
        self.assertAlmostEqual(
            result["tail_ge10"],
            math.fsum(lab.poisson_pmf(k, 8) for k in range(10, 80)),
            delta=1e-13,
        )

    def test_support_and_degenerate_boundaries(self):
        self.assertEqual(lab.binomial_pmf(1, 0, 0.5), 0.0)
        self.assertEqual(lab.binomial_pmf(0, 0, 0.5), 1.0)
        self.assertEqual(lab.binomial_pmf(0, 5, 0), 1.0)
        self.assertEqual(lab.binomial_pmf(5, 5, 1), 1.0)
        self.assertEqual(lab.hypergeometric_pmf(0, 4, 4, 2), 0.0)
        self.assertEqual(lab.poisson_pmf(0, 0), 1.0)
        self.assertEqual(lab.poisson_tail(0, 0), 1.0)
        self.assertEqual(lab.poisson_tail(1, 0), 0.0)

    def test_invalid_parameters_fail_closed(self):
        for call in (
            lambda: lab.binomial_pmf(True, 5, 0.5),
            lambda: lab.binomial_pmf(1, 5, float("nan")),
            lambda: lab.binomial_range(4, 3, 5, 0.5),
            lambda: lab.hypergeometric_pmf(0, 5, 6, 1),
            lambda: lab.hypergeometric_tail(0, 5, 1, 6),
            lambda: lab.poisson_pmf(1, -1),
            lambda: lab.poisson_tail(1.5, 8),
        ):
            with self.subTest(call=call):
                with self.assertRaises(ValueError):
                    call()


if __name__ == "__main__":
    unittest.main()
