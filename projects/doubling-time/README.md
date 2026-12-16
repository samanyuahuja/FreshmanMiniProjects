# Doubling Time

Compare the Rule of 72 with the compound-growth formula. Enter an annual
growth rate as a percentage between 0.01 and 100.

```sh
python3 projects/doubling-time/doubling_time.py 8
```

At 8%, the formula gives about 9.01 years and the rule gives 9.00 years.
The formula solves `(1 + rate / 100) ** years = 2` and allows fractional
years. The rule divides 72 by the percentage rate. Both assume a constant
rate and ignore fees, taxes, and cash flows.
