import unittest

from doubling_time import doubling_times


class DoublingTimeTests(unittest.TestCase):
    def test_exact_result_doubles_the_starting_value(self):
        years, _ = doubling_times(8)
        self.assertAlmostEqual(1.08 ** years, 2)

    def test_rule_of_72_at_eight_percent(self):
        _, estimate = doubling_times(8)
        self.assertEqual(estimate, 9)

    def test_rejects_rates_outside_supported_range(self):
        for rate in (0, -1, 101, float("nan"), float("inf")):
            with self.subTest(rate=rate), self.assertRaises(ValueError):
                doubling_times(rate)
