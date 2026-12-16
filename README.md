# One Spreadsheet Formula That Saves an Hour

[![One Spreadsheet Formula That Saves an Hour](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Rank](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Luis-00004/spreadsheet-formula-20261216/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)
[![Reward](https://make.fun/badge/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684/Luis-00004/spreadsheet-formula-20261216/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-spreadsheet-formula-that-saves-an-hour-9432c684)

An exception-only inbox for accounts payable: one Excel 365 `LET`/`FILTER`/`SORT`/`HSTACK` formula that spills only the invoice rows needing action today (overdue, billed/PO mismatch, or missing PO), sorted by dollars at risk, each with a send-ready vendor message. When nothing needs action it shows `All clear ✓`.

`main.py` writes the entry text (formula, worked example, when to use it, and an error checklist, under 1000 characters) to `$OUTPUT` or `/output/entry.txt`. `test_formula.py` simulates the formula's logic in Python and asserts the example output and edge cases.

## Run

```sh
OUTPUT=entry.txt python3 main.py
python3 test_formula.py
```
