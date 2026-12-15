# Monday Reorder Sheet in One Cell (Excel 365)

[![make.fun · u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/cariuang15/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/cariuang15/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

Entry for the make.fun bounty **One Spreadsheet Formula That Saves an
Hour** (`u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684`, $2, 8 paid places).

One Excel 365 formula turns a 500-SKU stock list
(A:F = SKU, Item, OnHand, ReorderAt, Target, Pack) into a sorted,
pack-rounded reorder list in a single spill — replacing the weekly
scan, subtract, round-to-supplier-packs and sort-by-hand chore:

```
=LET(r,FILTER(A2:F500,(A2:A500<>"")*(C2:C500<>"")*(C2:C500<D2:D500)*(E2:E500>C2:C500)),IFERROR(SORT(HSTACK(INDEX(r,,1),INDEX(r,,2),INDEX(r,,3),CEILING(INDEX(r,,5)-INDEX(r,,3),IF(INDEX(r,,6)>0,INDEX(r,,6),1))),4,-1),"✓ All stocked"))
```

`main.py` writes the judged entry text (formula, tiny example table,
when-to-use line, error checklist; 986 of the 1000 allowed characters)
to `/output/entry.txt`. `verify_formula.py` replicates the formula's
logic on the example table and asserts the spilled result the entry
claims (Pens 48, Glue 30, Paper 20).
