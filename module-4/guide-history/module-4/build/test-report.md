# Module 4 test report

Real output from the run on 2026-12-19.

| Command | Result |
|---|---|
| `uv run pytest tests/test_module4.py` (before) | `11 failed in 0.03s` |
| `uv run pytest tests/test_module4.py` (after) | `11 passed in 0.02s` |
| `uv run pytest` (every module's tests) | `43 passed in 45.12s` |
| `ask.py --receipt receipts/RC-14.png --as E012` | "I read this receipt": UDUPI CORNER, 2026-12-08, ₹1,800 |
| `ask.py "Yes, file it" --as E012` | "Approved automatically (AUTO-001). Claim EXP-0034 is filed", all six checks passed |
| `uv run check.py` | `Results: 8/8 checks passed` |

Example checks: "₹1,240 against the grade 3 limit of ₹2,500"; "expense on 2026-12-08 is 1 day old, against the limit of 30 days"; "CAFE AROMA on 2026-12-08 matches no earlier claim".

RC-01 was not filed, so the student's own done checks start clean. `git status` showed only `module-4/claim_rules.py` modified.
