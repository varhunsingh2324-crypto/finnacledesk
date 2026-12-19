# Module 4 requirements: decide_claim()

**Goal:** decide a confirmed receipt claim in plain Python, so no wording on a receipt can change the decision. The AI only reads the receipt.

## Functional requirements (each with its test)
1. **FIN-001 meal limit:** amount at or under the grade's limit passes; exactly at the limit passes, one rupee over goes to `manager_review`. *Tests:* `test_exactly_at_the_meal_limit_passes`, `test_one_rupee_over_...`, `test_the_limit_depends_on_the_grade`.
2. **FIN-003 deadline:** days from the expense date to the course date; 30 passes, 31 is refused under FIN-003. *Tests:* `test_thirty_days_old_passes`, `test_thirty_one_days_old_is_refused_by_fin_003`.
3. **FIN-008 duplicate:** same vendor (ignoring capitals and extra spaces) on the same date as an earlier claim is refused. *Tests:* `test_a_duplicate_is_refused_by_fin_008`, `test_same_vendor_on_another_day_is_not_a_duplicate`.
4. A duplicate that is also late is refused under FIN-008. *Test:* `test_a_duplicate_wins_over_the_deadline`.
5. All three pass: `approved`, decided_by `AUTO-001`. Three checks are always recorded, in rule order, each saying what was compared. *Tests:* `test_a_claim_that_passes_all_three_rules_is_approved`, `test_each_check_says_what_was_compared`.

## Guardrails
- **Pure function:** no AI call, no files, no database, no clock; everything arrives as arguments.
- **Fail safe:** anything not clearly fine (over the limit, or no limit for the grade) goes to `manager_review`, never `approved`. *Test:* `test_no_known_limit_for_the_grade_goes_to_the_manager`.
- Dates compared as `datetime.date`; duplicates found with a set of (vendor, date) pairs built once.
