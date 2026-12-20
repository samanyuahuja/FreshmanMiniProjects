from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("check_spaces.py")


class CheckerTests(unittest.TestCase):
    def run_checker(self, data):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "notes.txt"
            if data is not None:
                path.write_bytes(data)
            result = subprocess.run(
                [sys.executable, str(SCRIPT), str(path)],
                capture_output=True,
                text=True,
                check=False,
            )
            if data is not None:
                self.assertEqual(path.read_bytes(), data)
            return result

    def test_reports_crlf_and_unterminated_lines(self):
        result = self.run_checker(b"first \r\nclean\r\nlast\t")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(
            [line.split("notes.txt")[-1] for line in result.stdout.splitlines()],
            [":1: trailing whitespace", ":3: trailing whitespace"],
        )

    def test_clean_file_is_silent(self):
        result = self.run_checker(b"two words\n\nlast")
        self.assertEqual((result.returncode, result.stdout), (0, ""))

    def test_unreadable_input_reports_an_error(self):
        for data in (None, b"\xff"):
            with self.subTest(data=data):
                result = self.run_checker(data)
                self.assertEqual(result.returncode, 2)
                self.assertIn("Could not read", result.stderr)
