# Module 5 code generation plan

- [x] `TOKEN_FORM = re.compile(r"(EXP-\d+)\.(approve|reject)\.(\d+)\.([0-9a-f]{64})")`, used with `fullmatch`.
- [x] `sign()`: `hmac.new(key, payload.encode("utf-8"), hashlib.sha256).hexdigest()`.
- [x] `make_token()`: payload `claim_id.decision.expires_at`, then `.` and `sign(payload)`.
- [x] `check_token()`: 1) form (empty or wrong form -> invalid); 2) signature recomputed over the first three parts and compared with `hmac.compare_digest` (mismatch -> invalid); 3) `now >= expiry` -> expired with claim ID and decision; else ok.
- [x] `record_decision()`: one `UPDATE claims SET status = ?, decided_by = 'manager' WHERE claim_id = ? AND status = 'manager_review'`; return `rowcount == 1`; no commit, no read first.
- [x] Run the Module 5 tests, the whole suite, `approvals.py list` and `decide` (twice), and check.py.
