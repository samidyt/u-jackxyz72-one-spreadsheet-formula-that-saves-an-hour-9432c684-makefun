# One Spreadsheet Formula That Saves an Hour

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Python](https://img.shields.io/badge/python-3.x-green)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow)](LICENSE)

A make.fun bounty entry: a program that writes one reusable Excel 365
formula guide — the formula, a tiny example table, a when-to-use line and
an error checklist — to `entry.txt` in the output directory
(`MAKEFUN_OUTPUT_DIR`, default `/output`).

The formula returns the latest row per ID from an append-only log
(orders, tickets, CRM notes), replacing manual sorting, deduping and
deleting of stale rows.

## Run

```sh
python3 main.py
# or, with a custom output directory:
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## Entry

See `main.py` for the full entry text; running it writes `entry.txt`.
