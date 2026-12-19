# Module 3b execution plan

1. `guard.py`: fill `refusal_for()` (plain Python and a regex, no AI call).
2. `agent.py`: fill `answer()` with a LangGraph `StateGraph`.
3. No new test file: the locked `tests/test_module3b.py` covers every requirement.

**Not changed:** `handler.py`, `model_tools.py`, `mcp_runtime.py`, the MCP server, `tests/test_module3b.py`, `pyproject.toml`.
**Not built:** conversation memory, questions back, a YAML allow-list (full build only).
