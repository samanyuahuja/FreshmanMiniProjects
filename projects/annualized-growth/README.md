# Annualized Growth

Find the constant annual rate that would turn a starting value into an ending
value over a given number of years.

From this folder, run with Python 3:

```sh
python3 growth.py 100 121 2
```

The result is `10.00%`: growing 100 by 10% in each of two years gives 121.
All inputs must be positive and finite. You can enter fractional years, such
as `0.5` for six months.

Use the same units for both values. The rate uses only the start and end
values and does not account for deposits or withdrawals along the way.
