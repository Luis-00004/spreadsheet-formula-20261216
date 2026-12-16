#!/usr/bin/env python3
"""Simulate the Excel 365 formula's logic in stdlib Python and check the entry's claims."""
from datetime import date

from main import ENTRY

TODAY = date(2026, 12, 16)


def fmt_amount(a):
    # Excel & concatenation uses general format: 1200 -> "1200", 1200.5 -> "1200.5"
    return str(int(a)) if float(a).is_integer() else str(a)


def inbox(rows, today=TODAY):
    """rows: (vendor, invoice, due|None, billed, po|None, paid). Mirrors the LET formula."""
    out = []
    for v, i, d, a, o, p in rows:
        reasons = []
        if d is not None and d < today and p.upper() != "Y":  # Excel text compare is case-insensitive
            reasons.append("overdue")
        if o is not None and o != a:
            reasons.append("mismatch")
        if o is None:
            reasons.append("missing PO")
        r = " ".join(reasons)  # TRIM of the concatenated IFs
        if v != "" and r != "":
            out.append((v, i, r, a, f"Hi {v} {i}: {r} ${fmt_amount(a)}, fix today"))
    if not out:
        return "All clear ✓"
    out.sort(key=lambda row: row[3], reverse=True)  # SORT(...,4,-1), stable
    return out


def render(rows):
    result = inbox(rows)
    if isinstance(result, str):
        return result
    return "\n".join(f"{v} {i} {r} {fmt_amount(a)} {msg}" for v, i, r, a, msg in result)


# 1) The entry's worked example, exactly as claimed.
example = [
    ("Acme", "INV1", date(2026, 12, 10), 1200, 1200, ""),
    ("Beta", "INV2", date(2026, 12, 20), 800, 750, "Y"),
    ("Core", "INV3", date(2026, 12, 20), 500, None, ""),
    ("Duo", "INV4", date(2026, 12, 10), 300, 300, "Y"),
]
expected = (
    "Acme INV1 overdue 1200 Hi Acme INV1: overdue $1200, fix today\n"
    "Beta INV2 mismatch 800 Hi Beta INV2: mismatch $800, fix today\n"
    "Core INV3 missing PO 500 Hi Core INV3: missing PO $500, fix today"
)
assert render(example) == expected, render(example)
assert expected in ENTRY, "entry must claim exactly the simulated spill"
assert 950 <= len(ENTRY) <= 1000, len(ENTRY)

# 2) All clear: paid overdue + matching PO + future due -> single cell.
assert inbox([
    ("Duo", "INV4", date(2026, 12, 10), 300, 300, "Y"),
    ("Eve", "INV5", date(2026, 12, 20), 100, 100, ""),
]) == "All clear ✓"

# 3) Combined reasons: overdue + missing PO in one row.
assert render([("Fox", "INV6", date(2026, 12, 1), 900, None, "")]) == \
    "Fox INV6 overdue missing PO 900 Hi Fox INV6: overdue missing PO $900, fix today"

# 4) Blank vendor rows are ignored even with exceptions.
assert inbox([("", "INV7", date(2026, 12, 1), 9999, None, "")]) == "All clear ✓"

# 5) Paid overdue hidden; lowercase y also counts as paid (Excel compare).
assert inbox([("Gus", "INV8", date(2026, 12, 1), 700, 700, "y")]) == "All clear ✓"

# 6) Sort by $ at risk descending regardless of input order.
shuffled = [example[2], example[0], example[1]]
assert [row[0] for row in inbox(shuffled)] == ["Acme", "Beta", "Core"]

print(f"all tests passed; entry {len(ENTRY)} chars")
