# Module 5 requirements: signed links and "first click wins"

**Goal:** a manager decides claims the code can't approve, through Approve and Reject links that can't be forged, and only their first decision counts.

## Functional requirements (each with its test)
1. `sign()` is HMAC-SHA256 of the payload with the secret key, as 64 lower-case hex characters. *Test:* `test_the_signature_is_hmac_sha256_in_hex`.
2. `make_token()` gives `claim_id.decision.expiry.signature`, signing the first three parts joined by dots. *Test:* `test_a_good_link_works`.
3. `check_token()` returns `ok` for a good link. A changed claim, decision, expiry or signature, a link signed with another key, or a badly formed or empty token is `("invalid", "", "")`. *Tests:* `test_a_changed_letter_is_refused`, `test_a_link_signed_with_another_key_is_refused`, `test_a_badly_formed_token_is_refused`.
4. At or after the expiry the link is `expired`, with its claim ID and decision. Form and signature are checked first, so invalid wins. *Test:* `test_an_expired_link_is_refused`.
5. `record_decision()` records the first click only; a second click, or a claim that isn't waiting, changes nothing. *Tests:* `test_the_first_click_records_the_decision`, `test_a_second_click_changes_nothing`, `test_a_claim_that_is_not_waiting_is_never_changed`.

## Guardrails
- Signatures are compared with `hmac.compare_digest`, never `==`, so timing reveals nothing.
- "First click wins" is one guarded UPDATE (`WHERE claim_id = ? AND status = 'manager_review'`) using its row count, with no read first, so two clicks at once can't both win.
- `record_decision()` doesn't commit; `approvals.py` owns the transaction.
- The key stays in `data/approval.key` (in `.gitignore`); never printed, logged or committed.
