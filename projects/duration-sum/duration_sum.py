"""Add elapsed durations in M:SS or H:MM:SS format."""

import argparse
import re


def parse_duration(value):
    if not re.fullmatch(r"[0-9]+(?::[0-9]{2}){1,2}", value):
        raise ValueError(f"{value!r}: expected M:SS or H:MM:SS")
    parts = [int(part) for part in value.split(":")]
    if any(part >= 60 for part in parts[1:]):
        raise ValueError(f"{value!r}: trailing fields must be below 60")
    total = 0
    for part in parts:
        total = total * 60 + part
    return total


def format_duration(seconds):
    hours, remainder = divmod(seconds, 3600)
    minutes, seconds = divmod(remainder, 60)
    return f"{hours}:{minutes:02d}:{seconds:02d}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("durations", nargs="+")
    args = parser.parse_args()
    try:
        total = sum(map(parse_duration, args.durations))
    except ValueError as error:
        parser.error(str(error))
    print(format_duration(total))


if __name__ == "__main__":
    main()
