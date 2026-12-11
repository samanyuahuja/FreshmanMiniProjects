import unittest

from duration_sum import format_duration, parse_duration


class DurationTests(unittest.TestCase):
    def test_adds_mixed_formats(self):
        total = parse_duration("55:40") + parse_duration("1:04:30")
        self.assertEqual(format_duration(total), "2:00:10")

    def test_allows_minutes_above_59_in_short_form(self):
        self.assertEqual(parse_duration("90:00"), 5400)

    def test_rejects_invalid_fields(self):
        for value in ("1:60", "1:60:00", "-1:00", "1:2"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                parse_duration(value)
