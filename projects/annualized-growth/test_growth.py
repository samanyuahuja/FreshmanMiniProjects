import unittest

from growth import annualized_growth


class AnnualizedGrowthTests(unittest.TestCase):
    def test_growth_compounds_over_multiple_years(self):
        self.assertAlmostEqual(annualized_growth(100, 121, 2), 0.10)

    def test_decrease_has_negative_rate(self):
        self.assertAlmostEqual(annualized_growth(100, 81, 2), -0.10)

    def test_half_year_growth_is_annualized(self):
        self.assertAlmostEqual(annualized_growth(100, 110, 0.5), 0.21)

    def test_invalid_values_are_rejected(self):
        for args in [(0, 100, 1), (100, float("inf"), 1), (100, 110, -1)]:
            with self.subTest(args=args), self.assertRaisesRegex(ValueError, "positive and finite"):
                annualized_growth(*args)

    def test_unrepresentable_growth_is_rejected(self):
        with self.assertRaisesRegex(ValueError, "rate is too large"):
            annualized_growth(1, 10, 0.001)
