"""Compare the top-level keys of two JSON objects."""

import argparse
import json
from pathlib import Path


def compare_keys(before, after):
    if not isinstance(before, dict) or not isinstance(after, dict):
        raise ValueError("Both inputs must be JSON objects.")
    return sorted(after.keys() - before.keys()), sorted(before.keys() - after.keys())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    args = parser.parse_args()
    try:
        added, removed = compare_keys(
            json.loads(args.before.read_text(encoding="utf-8")),
            json.loads(args.after.read_text(encoding="utf-8")),
        )
    except (OSError, ValueError) as error:
        parser.error(str(error))
    print(json.dumps({"added": added, "removed": removed}, indent=2))


if __name__ == "__main__":
    main()
