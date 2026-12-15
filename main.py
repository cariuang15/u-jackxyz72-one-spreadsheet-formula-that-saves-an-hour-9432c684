#!/usr/bin/env python3
"""Monday Reorder Sheet in One Cell (Excel 365).

Entry for make.fun bounty "One Spreadsheet Formula That Saves an Hour"
(u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684).

Writes one deterministic text (<=1000 chars) to /output/entry.txt:
one reusable Excel 365 formula that turns a 500-SKU stock list into a
sorted, pack-rounded reorder list, with a tiny example table, a
when-to-use line and an error checklist. No network, no randomness.
"""

import os

ENTRY = 'Monday Reorder Sheet in One Cell (Excel 365)\nA:F = SKU, Item, OnHand, ReorderAt, Target, Pack. Paste in H2; spills SKU, Item, OnHand, Order:\n=LET(r,FILTER(A2:F500,(A2:A500<>"")*(C2:C500<>"")*(C2:C500<D2:D500)*(E2:E500>C2:C500)),IFERROR(SORT(HSTACK(INDEX(r,,1),INDEX(r,,2),INDEX(r,,3),CEILING(INDEX(r,,5)-INDEX(r,,3),INDEX(r,,6))),4,-1),"✓ All stocked"))\nIn (A:F):\nA-1 Pens 3 10 50 12\nB-2 Tape 40 10 60 10\nC-3 Glue 0 8 30 10\nD-4 Paper 9 10 25 5\nE-5 Clips blank 10 40 10\nSpills:\nA-1 Pens 3 48\nC-3 Glue 0 30\nD-4 Paper 9 20\nTape stocked, Clips uncounted; 48 = 47 needed in packs of 12.\nUse when: weekly stock check over 500 SKUs — no scanning, subtracting, pack-rounding or sorting by hand; it rebuilds as counts change.\nChecklist:\n• #SPILL! — clear cells below/right of H2.\n• Item missing — OnHand as text ("3") never reads low; retype as number.\n• Blank OnHand skipped: type 0 for an empty shelf.\n• OrderQty 0 — Pack blank/0; set Pack ≥1.\n• Past row 500 ignored — widen all 500s together.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open("/output/entry.txt", "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == ENTRY
    assert 1 <= len(written) <= 1000, "gate: 1-1000 characters"
    assert written.strip()
    for part in ("=LET(r,FILTER(", "Spills:", "Use when:", "Checklist:"):
        assert part in written, part


if __name__ == "__main__":
    main()
