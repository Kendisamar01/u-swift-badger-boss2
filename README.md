# One Word for the Boss

Writes one word describing the boss to `entry.txt`.

## Entry

`Ringmaster`

The word is a real occupation and a workplace descriptor, and it lands as a joke about a boss who keeps a chaotic show on the rails.

## How it runs

`main.py` uses only the Python standard library. It validates the word (one token, 1-30 characters, UTF-8, no control characters) and writes it with `Path.write_bytes`, so the output file gets normal default permissions.

By default the file is written to `/output/entry.txt`. Set `MAKEFUN_OUTPUT_DIR` to a different directory for a local test:

```sh
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## License

MIT. See [LICENSE](LICENSE).
