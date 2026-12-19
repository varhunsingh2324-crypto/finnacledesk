# Module 3a requirements: get_my_expense_claims

**Goal:** an MCP tool that returns the asking employee's own expense claims, so the agent (Module 3b) can answer "What is the status of my last claim?".

## Functional requirements (each with its test)
1. Returns only the asker's claims. *Test:* `test_an_employee_sees_only_their_own_claims`, `tools_check.py --as E017`.
2. Newest first, by `expense_date`. *Test:* `test_claims_come_newest_first` (E012: EXP-0031, then EXP-0027).
3. Every CSV column is returned; dates stay YYYY-MM-DD; amount is a whole number of rupees; an empty `decided_by` stays `""`. *Test:* `test_each_claim_has_the_described_fields`.
4. An unknown employee gets `[]`. *Test:* `test_an_unknown_employee_gets_no_claims`, `tools_check.py --as E999`.
5. The CSV is read on every call.

## Guardrails
- **No inputs at all:** the model writes tool arguments, so it must have no way to name an employee. Enforced by a tool signature with only `ctx`, and a Pydantic model with `extra="forbid"`. *Test:* `test_the_tool_takes_no_inputs`.
- **The asker comes from `_meta`,** set by the desk, read with `getattr(ctx.request_context.meta, "asker_id", None)`.
- **No asker, no data:** raises "No asker_id in request metadata". *Test:* `test_a_call_with_no_asker_is_refused`.
- **Logs to standard error only;** no `print()` in the server.
- `mcp` stays at 1.30.0; keys stay in `.env`.
