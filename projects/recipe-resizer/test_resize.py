from pathlib import Path
import subprocess
import sys
import unittest


def resize(*args):
    script = Path(__file__).with_name("resize.py")
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        check=False,
    )


class RecipeResizerTests(unittest.TestCase):
    def test_scales_multiple_amounts_without_rounding(self):
        result = resize("4", "6", "1/2", "2")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.splitlines(), ["3/4", "3"])

    def test_scales_down_from_decimal_input(self):
        result = resize("4", "1", "0.1")
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout.strip(), "1/40")

    def test_rejects_invalid_amounts_and_serving_counts(self):
        for args in [("0", "2", "1"), ("4", "-2", "1"), ("4", "2", "1/0")]:
            with self.subTest(args=args):
                result = resize(*args)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)
