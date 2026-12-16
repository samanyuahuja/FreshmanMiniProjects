"""Compare the Rule of 72 with the compound-growth formula."""

import argparse
import math


def doubling_times(rate_percent):
    if not math.isfinite(rate_percent) or not 0.01 <= rate_percent <= 100:
        raise ValueError("Enter a rate from 0.01 to 100 percent.")
    exact = math.log(2) / math.log1p(rate_percent / 100)
    return exact, 72 / rate_percent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("rate", type=float, help="annual growth rate in percent")
    args = parser.parse_args()
    try:
        exact, estimate = doubling_times(args.rate)
    except ValueError as error:
        parser.error(str(error))
    print(f"Compound formula: {exact:.2f} years")
    print(f"Rule of 72: {estimate:.2f} years")


if __name__ == "__main__":
    main()
