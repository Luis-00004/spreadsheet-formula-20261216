#!/usr/bin/env python3
"""Write the spreadsheet-formula entry text to OUTPUT (default /output/entry.txt)."""
import os
from pathlib import Path

ENTRY = """EXCEPTION-ONLY INBOX (Excel 365, H2). A Vendor B Inv C Due D Billed$ E PO$ F Paid:
=LET(v,A2:A50,i,B2:B50,d,C2:C50,a,D2:D50,o,E2:E50,p,F2:F50,r,TRIM(IF((d<>"")*(d<TODAY())*(p<>"Y"),"overdue ","")&IF((o<>"")*(o<>a),"mismatch ","")&IF(o="","missing PO","")),IF(SUM((v<>"")*(r<>"")),SORT(FILTER(HSTACK(v,i,r,a,"Hi "&v&" "&i&": "&r&" $"&a&", fix today"),(v<>"")*(r<>"")),4,-1),"All clear ✓"))
2026-12-16, Dec dues:
Acme|INV1|12-10|1200|1200|
Beta|INV2|12-20|800|750|Y
Core|INV3|12-20|500||
Duo|INV4|12-10|300|300|Y
Spills (Duo paid, hidden):
Acme INV1 overdue 1200 Hi Acme INV1: overdue $1200, fix today
Beta INV2 mismatch 800 Hi Beta INV2: mismatch $800, fix today
Core INV3 missing PO 500 Hi Core INV3: missing PO $500, fix today
Use: daily AP chase; today's actions, big $ first, ready msg; else All clear ✓.
Errors: #SPILL! clear right/below; dates/$ not text (text date never overdue; text $ false mismatch); Paid Y/y, no spaces; rows>49 raise 50; #NAME? needs 365 not Sheets; locale ; for ,.
"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of range"
    out = Path(os.environ.get("OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
