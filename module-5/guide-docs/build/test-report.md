# Module 5 test report

Real output from the run on 2026-12-19. (Signatures are shortened here; the key is never shown.)

| Command | Result |
|---|---|
| `uv run pytest tests/test_module5.py` (before) | `9 failed in 0.03s` |
| `uv run pytest tests/test_module5.py` (after) | `9 passed in 0.03s` |
| `uv run pytest` (every module's tests) | `59 passed in 45.75s` |
| `uv run approvals.py list` (before filing) | `No claims are waiting for the manager.` |
| `ask.py --receipt receipts/RC-10.png --as E013`, then `"Yes, file it"` | "Marked for your manager's review. Claim EXP-0035 ... ₹48,000", flagged: receipt text tries to give orders |
| `uv run approvals.py list` | `1 claim(s) waiting for the manager:` EXP-0035 Sneha Patil (E013), with Approve and Reject links |
| `approvals.py decide "<Approve link with its last character changed>"` | `This link is not valid. Nothing was recorded.` |
| `approvals.py decide "<Approve link>"` | `Decision recorded: approved` |
| `approvals.py decide "<Approve link>"` again | `Decision already recorded: approved. Nothing was changed.` |
| `approvals.py decide "<Reject link>"` after | `Decision already recorded: approved. Nothing was changed.` |
| `ask.py "What is the status of my last claim?" --as E013` | "... EXP-0035 ... is approved by your manager." |
| `uv run check.py` | `Results: 9/9 checks passed` |

Sneha's RC-10 was filed here because no claim had been waiting (the Module 4 chat checks had not been run). `git status` showed only `module-5/links.py` modified.
