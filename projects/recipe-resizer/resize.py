"""Scale recipe amounts from one serving count to another."""

import argparse
from fractions import Fraction


def positive_fraction(text):
    try:
        value = Fraction(text)
    except (ValueError, ZeroDivisionError) as error:
        raise argparse.ArgumentTypeError(f"invalid number: {text}") from error
    if value <= 0:
        raise argparse.ArgumentTypeError("amounts and serving counts must be positive")
    return value


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=positive_fraction, help="original servings")
    parser.add_argument("target", type=positive_fraction, help="target servings")
    parser.add_argument("amounts", type=positive_fraction, nargs="+")
    args = parser.parse_args(argv)

    ratio = args.target / args.original
    for amount in args.amounts:
        print(amount * ratio)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
