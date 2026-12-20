# Trailing Space Checker

Find lines that end in a space or tab without changing the file.

Run from this folder with Python 3.9 or newer:

```sh
python3 check_spaces.py notes.txt
```

If line 2 ends in a space, the checker prints:

```text
notes.txt:2: trailing whitespace
```

A clean file produces no output and exits with status 0. Matches return 1.
An unreadable file or invalid UTF-8 returns 2.

The checker reads one UTF-8 text file at a time. It checks spaces and tabs only,
and it also reports matches on the final line if the file has no closing newline.
