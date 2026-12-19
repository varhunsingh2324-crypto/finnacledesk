# Module 3a code generation plan

- [x] Import `csv`, `Path` and `ConfigDict` in `server.py`.
- [x] `CLAIMS_FILE` points at `data/expense_claims.csv`, relative to the package, not the current folder.
- [x] `GetMyExpenseClaimsInput(BaseModel)` with `model_config = ConfigDict(extra="forbid")`: accepts no fields.
- [x] `_read_claims_of(asker_id)`: read the CSV on every call, keep the asker's rows, turn `amount` into an int, sort by `expense_date` newest first.
- [x] `@mcp.tool() get_my_expense_claims(ctx)`: check the empty input; read the asker with the given `asker_id_from(ctx)` (which is `getattr(ctx.request_context.meta, "asker_id", None)`); raise `ValueError("No asker_id in request metadata ...")` if missing; log to stderr; return JSON.
- [x] Description for the model: what it returns, every field and its format, and that it takes no input.
- [x] Run the tests, `tools_check.py` for E017, E012 and E999, and `check.py`.
