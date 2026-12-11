# Duration Sum

Add elapsed times from recordings, workouts, or study sessions. Enter each
duration as minutes and seconds (`M:SS`) or hours, minutes, and seconds
(`H:MM:SS`). The result always uses `H:MM:SS`.

```sh
python3 projects/duration-sum/duration_sum.py 55:40 1:04:30
```

This prints `2:00:10`. The first field can exceed 59, but every field
after a colon must have two digits and be below 60. Negative durations and
fractions of a second are not supported.
