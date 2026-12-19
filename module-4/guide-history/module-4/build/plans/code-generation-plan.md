# Module 4 code generation plan

- [x] `_as_date()`: turn a date or "YYYY-MM-DD" text into a `datetime.date`, so dates are compared as dates.
- [x] `_vendor_key()`: collapse spaces and use capitals ("Cafe  Aroma " -> "CAFE AROMA").
- [x] `_rupees()`: whole rupees with commas, such as ₹2,500.
- [x] FIN-001: look up the grade's limit; no limit -> not passed; otherwise `amount <= limit`.
- [x] FIN-003: `(today - expense_date).days <= max_age_days`.
- [x] FIN-008: build `seen = {(vendor_key, date) for each earlier claim}` once; the check is `(vendor, date) in seen`, one lookup however many claims there are.
- [x] Record the three checks in rule order, each with rule_id, name, checked and passed.
- [x] Decide: duplicate -> refused FIN-008; else late -> refused FIN-003; else within limit -> approved AUTO-001; else manager_review with decided_by "".
- [x] Run the Module 4 tests, the whole suite, the RC-14 receipt through ask.py, and check.py.
