"""Find the constant annual rate implied by two values."""

import argparse
import math


def annualized_growth(start: float, end: float, years: float) -> float:
    """Return a rate as a decimal, not a percentage."""
    if not all(math.isfinite(value) and value > 0 for value in (start, end, years)):
        raise ValueError("starting value, ending value, and years must be positive and finite")
    try:
        rate = math.expm1((math.log(end) - math.log(start)) / years)
    except OverflowError as error:
        raise ValueError("annualized rate is too large") from error
    if not math.isfinite(rate):
        raise ValueError("annualized rate is too large")
    return rate


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start", type=float)
    parser.add_argument("end", type=float)
    parser.add_argument("years", type=float)
    args = parser.parse_args()
    try:
        rate = annualized_growth(args.start, args.end, args.years)
    except ValueError as error:
        parser.error(str(error))
    print(f"{rate:.2%}")


if __name__ == "__main__":
    main()
