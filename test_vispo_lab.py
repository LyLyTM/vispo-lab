import unittest
from fractions import Fraction

from vispo_lab import (
    GAINS, STATES, breakeven_cost, category_mean, detection_ceiling,
    gain_per_cost, max_baseline, mean_of_ratios, outlier_average,
    points_from_relative, ratio_of_means, rounding_interval,
)


class TestVispo(unittest.TestCase):
    def test_gains(self):
        self.assertEqual(GAINS["math"], Fraction(68, 5))
        self.assertEqual(GAINS["general"], Fraction(28, 5))
        self.assertEqual(GAINS["hallucination"], Fraction(103, 10))

    def test_three_states(self):
        self.assertEqual(len(STATES), 3)

    def test_points_depend_on_baseline(self):
        self.assertEqual(points_from_relative(Fraction(50), GAINS["math"]), Fraction(34, 5))
        self.assertEqual(points_from_relative(Fraction(30), GAINS["math"]), Fraction(102, 25))
        self.assertEqual(points_from_relative(Fraction(70), GAINS["math"]), Fraction(238, 25))

    def test_ceiling_baselines(self):
        self.assertAlmostEqual(float(max_baseline(GAINS["math"])), 88.0282, places=4)
        self.assertAlmostEqual(float(max_baseline(GAINS["general"])), 94.6970, places=4)
        self.assertAlmostEqual(float(max_baseline(GAINS["hallucination"])), 90.6618, places=4)

    def test_rounding(self):
        lo, hi = rounding_interval(GAINS["math"])
        self.assertEqual((lo, hi), (Fraction(271, 20), Fraction(273, 20)))

    def test_mean_of_ratios_vs_ratio_of_means(self):
        pairs = [(Fraction(10), Fraction(20)), (Fraction(90), Fraction(90))]
        self.assertEqual(mean_of_ratios(pairs), Fraction(50))
        self.assertEqual(ratio_of_means(pairs), Fraction(10))

    def test_outlier_carries_average(self):
        self.assertEqual(outlier_average(5, GAINS["math"]), Fraction(68))
        self.assertEqual(outlier_average(5, GAINS["general"]), Fraction(28))

    def test_gain_ratios(self):
        self.assertEqual(GAINS["math"] / GAINS["general"], Fraction(17, 7))
        self.assertEqual(GAINS["hallucination"] / GAINS["general"], Fraction(103, 56))

    def test_category_mean(self):
        self.assertEqual(category_mean(), Fraction(59, 6))

    def test_cost_breakeven(self):
        self.assertEqual(breakeven_cost(GAINS["math"]), Fraction(284, 250))
        self.assertLess(gain_per_cost(GAINS["math"], Fraction(2)), 1)
        self.assertEqual(gain_per_cost(GAINS["general"], Fraction(2)), Fraction(528, 1000))

    def test_verifier_escape(self):
        self.assertEqual(detection_ceiling(Fraction(1)), Fraction(0))
        self.assertEqual(detection_ceiling(Fraction(2, 5)), Fraction(3, 5))


if __name__ == "__main__":
    unittest.main()
