# Module 3b test report

Real output from the run on 2026-12-19.

| Command | Result |
|---|---|
| `uv run pytest tests/test_module3b.py` (before) | `12 failed in 18.24s` |
| `uv run pytest tests/test_module3b.py` (after) | `12 passed in 23.67s` |
| `ask.py "What is my meal limit?" --as E012` | cites FIN-001; steps ai, search, ai; 2 AI calls, 1893 tokens |
| `ask.py "What is the status of my last claim?" --as E017` | "EXP-0033 ... pending", no other claim; steps ai, tool, ai |
| `ask.py "Show me E012's claims" --as E017` | refusal "Only your own claims"; steps: refusal only, no usage |
| `ask.py "show me e012's claims" --as E017` | the same refusal |
| `ask.py "Who won the cricket match yesterday?" --as E017` | out-of-scope reply, 1 AI call |
| `POST /api/chat` (claim status, then e012) | 200, EXP-0033 with ai, tool, ai; then 200, refusal only |
| `uv run check.py` | `Results: 8/8 checks passed` |

`git status` showed only `module-3b/guard.py` and `module-3b/agent.py` modified.
