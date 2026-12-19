# Module 5: requirement questions

Built with Claude Code. The answers are the student guide's suggested answers (page 05, Stop 1).

1. Is a link valid at the exact moment it expires?
[Answer]: No: at or after the expiry it is expired.

2. If a token is both badly formed and expired, which wins?
[Answer]: Invalid wins: check the form and the signature before the expiry. Sign the first three parts joined by dots, and compare signatures with hmac.compare_digest, never ==.

3. Must the claim ID look like EXP- and digits?
[Answer]: Yes.

4. What about an empty token?
[Answer]: Return ('invalid', '', '').

5. What happens to the transaction when the claim isn't waiting?
[Answer]: record_decision() is one UPDATE with WHERE claim_id = ? AND status = 'manager_review', and the row count says whether it changed a row. No separate read first. approvals.py commits; record_decision() doesn't.

6. Should we add our own extra tests?
[Answer]: No, the locked tests are enough. The secret key stays in data/approval.key; it is never printed, logged or committed.

7. What does check_token() return for an expired link?
[Answer]: For an expired link, return the claim ID and the decision it read. For an invalid link, return '' for both.
