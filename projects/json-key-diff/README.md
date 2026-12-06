# JSON Key Diff

Check which top-level keys were added or removed between two JSON files.
The command ignores changes to values and does not inspect nested objects.

Save `{"port": 80, "debug": true}` as `before.json` and
`{"port": 8080, "host": "localhost"}` as `after.json`. From the repository
root, run:

```sh
python3 projects/json-key-diff/key_diff.py before.json after.json
```

The output lists `host` under `added` and `debug` under `removed`.
It does not list `port` because that key exists in both files.
