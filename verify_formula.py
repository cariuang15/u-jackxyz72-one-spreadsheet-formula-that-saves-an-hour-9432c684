#!/usr/bin/env python3
"""Replicate the Excel formula's logic on the example table and check
the spilled result claimed in the entry text.

Formula (Excel 365), data A:F = SKU, Item, OnHand, ReorderAt, Target, Pack:
=LET(r,FILTER(A2:F500,(A2:A500<>"")*(C2:C500<>"")*(C2:C500<D2:D500)*(E2:E500>C2:C500)),
 IFERROR(SORT(HSTACK(INDEX(r,,1),INDEX(r,,2),INDEX(r,,3),
 CEILING(INDEX(r,,5)-INDEX(r,,3),INDEX(r,,6))),4,-1),"All stocked"))
"""
import math

ROWS = [
    ("A-1", "Pens", 3, 10, 50, 12),
    ("B-2", "Tape", 40, 10, 60, 10),    # stocked: 40 >= 10, excluded
    ("C-3", "Glue", 0, 8, 30, 10),
    ("D-4", "Paper", 9, 10, 25, 5),
    ("E-5", "Clips", None, 10, 40, 10),  # blank OnHand, skipped
]

def reorder(rows):
    out = []
    for sku, item, on, reorder_at, target, pack in rows:
        if sku and on is not None and on < reorder_at and target > on:
            order = math.ceil((target - on) / pack) * pack  # CEILING
            out.append((sku, item, on, order))
    return sorted(out, key=lambda r: -r[3])  # SORT by col 4, -1

result = reorder(ROWS)
print(result)
assert result == [("A-1", "Pens", 3, 48), ("C-3", "Glue", 0, 30),
                  ("D-4", "Paper", 9, 20)]
# 48 = CEILING(50-3, 12); 30 = CEILING(30-0, 10); 20 = CEILING(25-9, 5)
assert reorder([("X", "Y", 50, 10, 60, 5)]) == []  # -> "All stocked"
print("OK: example spills exactly as the entry claims")
