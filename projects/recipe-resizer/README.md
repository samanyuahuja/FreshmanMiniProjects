# Recipe Resizer

Scale ingredient amounts when you want more or fewer servings than a recipe makes.

From this folder, use Python 3 to enter the original serving count, the new
serving count, and then each ingredient amount:

```sh
python3 resize.py 4 6 1/2 2
```

The command prints `3/4` and `3` on separate lines. Keep the original units:
half a cup becomes three quarters of a cup, and two teaspoons become three.

Use positive numbers such as `2`, `0.5`, or `1/2`. Enter mixed numbers as
improper fractions, such as `3/2` for one and a half. The tool scales amounts
only; it does not convert units or adjust cooking times.
