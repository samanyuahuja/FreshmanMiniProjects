"""Report lines that end with spaces or tabs without editing the file."""

import argparse
from pathlib import Path
import sys
from typing import Iterable


def trailing_space_lines(lines: Iterable[str]) -> list[int]:
    """Return one-based line numbers, including an unterminated final line."""
    return [
        number
        for number, line in enumerate(lines, start=1)
        if line.rstrip("\r\n").endswith((" ", "\t"))
    ]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path, help="UTF-8 text file to check")
    args = parser.parse_args(argv)

    try:
        with args.path.open(encoding="utf-8") as source:
            matches = trailing_space_lines(source)
    except (OSError, UnicodeError) as error:
        print(f"Could not read {args.path}: {error}", file=sys.stderr)
        return 2

    for number in matches:
        print(f"{args.path}:{number}: trailing whitespace")
    return 1 if matches else 0


if __name__ == "__main__":
    raise SystemExit(main())
