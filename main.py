#!/usr/bin/env python3
"""One Spreadsheet Formula That Saves an Hour — make.fun entry.

Writes the entry (formula + example table + when-to-use line + error
checklist) to entry.txt in the output directory.
"""
import os
from pathlib import Path

ENTRY = """Excel 365: latest row per ID from a log, no manual sort/delete:

=LET(s,SORT(FILTER(A2:C1000,A2:A1000<>""),3,-1),FILTER(s,MATCH(INDEX(s,,1),INDEX(s,,1),0)=SEQUENCE(ROWS(s))))

Example (A=ID, B=Status, C=Updated):
101 | Shipped | 2026-12-10
102 | Paid | 2026-12-09
101 | Delivered | 2026-12-12
103 | Paid | 2026-12-11
102 | Refunded | 2026-12-13
Result:
102 | Refunded | 2026-12-13
101 | Delivered | 2026-12-12
103 | Paid | 2026-12-11

Use when: an append-only log (orders, tickets, CRM) grows daily and you need one current row per ID; paste once, it rebuilds as rows land, instead of sorting/deduping/deleting hundreds of stale rows.

Checklist:
- #NAME? Needs Microsoft 365 (LET/FILTER/SEQUENCE).
- Dates as text sort wrong: select C, Data > Text to Columns > Finish.
- Rows past 1000 ignored: raise both 1000s together.
- Same ID + timestamp: add a time, else "latest" is ambiguous.
- #SPILL! Clear cells below/right of the formula.
- Blank IDs drop out; newest blank-status row still wins."""


def check_gate(text: str) -> None:
    """Fail loudly rather than emit an entry the gate would reject."""
    assert 1 <= len(text) + 1 <= 1000, f"entry+newline is {len(text) + 1} chars, gate is 1-1000"
    assert text.strip(), "entry must not be only white space"
    for part in ("=LET(s,SORT(FILTER(", "Example (", "Result:", "Use when:", "Checklist:"):
        assert part in text, f"missing required part: {part}"


def check_example() -> None:
    """Simulate the formula on the example table; assert the shown result.

    SORT by Updated descending, then keep a row only where MATCH(ID) equals
    its position, i.e. the first (newest) occurrence of each ID.
    """
    rows = [
        (101, "Shipped", "2026-12-10"),
        (102, "Paid", "2026-12-09"),
        (101, "Delivered", "2026-12-12"),
        (103, "Paid", "2026-12-11"),
        (102, "Refunded", "2026-12-13"),
    ]
    s = sorted((r for r in rows if r[0] != ""), key=lambda r: r[2], reverse=True)
    ids = [r[0] for r in s]
    out = [r for i, r in enumerate(s, 1) if ids.index(r[0]) + 1 == i]
    assert out == [
        (102, "Refunded", "2026-12-13"),
        (101, "Delivered", "2026-12-12"),
        (103, "Paid", "2026-12-11"),
    ], out


def main() -> None:
    check_gate(ENTRY)
    check_example()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
