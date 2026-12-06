import unittest

from key_diff import compare_keys


class KeyDiffTests(unittest.TestCase):
    def test_added_and_removed_keys_are_sorted(self):
        self.assertEqual(
            compare_keys({"z": 0, "b": 1}, {"y": 2, "a": 3}),
            (["a", "y"], ["b", "z"]),
        )

    def test_ignores_value_changes(self):
        self.assertEqual(compare_keys({"x": 1}, {"x": 2}), ([], []))

    def test_rejects_non_objects(self):
        with self.assertRaisesRegex(ValueError, "JSON objects"):
            compare_keys({}, [])
