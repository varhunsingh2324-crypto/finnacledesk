"""Module 4: the claim decision, in plain Python. No AI call, no files, no database.

claim_decision.py (given) gathers everything this function needs and calls it.
"""

from datetime import date


def _as_date(value) -> date:
    """A real date, so dates are compared as dates and never as text."""
    return value if isinstance(value, date) else date.fromisoformat(str(value).strip())


def _vendor_key(vendor) -> str:
    """The vendor ignoring capitals and extra spaces: "Cafe  Aroma " -> "CAFE AROMA"."""
    return " ".join(str(vendor or "").split()).upper()


def _rupees(amount: float) -> str:
    """Whole rupees with commas, for example ₹2,500 (paise only if there are any)."""
    amount = float(amount)
    return f"₹{amount:,.0f}" if amount.is_integer() else f"₹{amount:,.2f}"


def decide_claim(claim: dict, rules: dict, earlier_claims: list[dict], today: date) -> dict:
    """Decide one confirmed claim with three rules.

    claim: employee_id, grade (a text such as "3", or "" if unknown), vendor,
           expense_date (YYYY-MM-DD), amount (rupees, a number).
    rules: {"meal_limit": {"1": 1500.0, "2": 2000.0, "3": 2500.0}, "max_age_days": 30}
    earlier_claims: this employee's claims already on file, each with vendor and expense_date.
    today: the course's business date.

    The three rules, in this order:
    - FIN-001 meal limit: amount at or under the limit for the employee's grade passes.
    - FIN-003 deadline: an expense at most max_age_days old passes (30 days passes, 31 fails).
    - FIN-008 duplicate: refused if an earlier claim has the same vendor and date. Vendors match
      ignoring capitals and extra spaces ("Cafe  Aroma" is "CAFE AROMA"). Build a set of
      (vendor, date) pairs from earlier_claims, so each check is one lookup.

    Return {"decision": ..., "decided_by": ..., "checks": [...]}:
    - "refused" with decided_by "FIN-008" if a duplicate, else "FIN-003" if past the deadline;
    - "approved" with decided_by "AUTO-001" only if all three rules pass;
    - otherwise "manager_review" with decided_by "" (for example over the meal limit, or no
      limit known for the grade): anything not clearly fine goes to a person, never to approval.
    Each check is {"rule_id": ..., "name": ..., "checked": "<what was compared>", "passed": True/False}.
    """
    amount = float(claim["amount"])
    grade = str(claim.get("grade") or "").strip()
    expense_date = _as_date(claim["expense_date"])
    vendor = _vendor_key(claim["vendor"])

    # FIN-001: the meal limit for the employee's grade. No known limit means it can't pass.
    limit = rules.get("meal_limit", {}).get(grade)
    if limit is None:
        within_limit = False
        limit_checked = f"{_rupees(amount)}: no meal limit is known for grade {grade or 'unknown'}"
    else:
        within_limit = amount <= float(limit)
        limit_checked = f"{_rupees(amount)} against the grade {grade} limit of {_rupees(limit)}"

    # FIN-003: the deadline, counted in days from the expense date to the course date.
    max_age = int(rules.get("max_age_days", 30))
    age_days = (today - expense_date).days
    in_time = age_days <= max_age
    day_word = "day" if abs(age_days) == 1 else "days"
    age_checked = f"expense on {expense_date.isoformat()} is {age_days} {day_word} old, against the limit of {max_age} days"

    # FIN-008: duplicates. The set is built once, so each check is a single lookup.
    seen = {(_vendor_key(e.get("vendor")), _as_date(e.get("expense_date"))) for e in earlier_claims}
    duplicate = (vendor, expense_date) in seen
    dup_checked = (f"{vendor} on {expense_date.isoformat()} "
                   + ("matches an earlier claim" if duplicate else "matches no earlier claim"))

    checks = [
        {"rule_id": "FIN-001", "name": "Meal limit for the grade", "checked": limit_checked, "passed": within_limit},
        {"rule_id": "FIN-003", "name": f"Claimed within {max_age} days", "checked": age_checked, "passed": in_time},
        {"rule_id": "FIN-008", "name": "Not a duplicate", "checked": dup_checked, "passed": not duplicate},
    ]

    if duplicate:  # the more serious reason wins
        decision, decided_by = "refused", "FIN-008"
    elif not in_time:
        decision, decided_by = "refused", "FIN-003"
    elif within_limit:
        decision, decided_by = "approved", "AUTO-001"
    else:  # not clearly fine: a person decides
        decision, decided_by = "manager_review", ""
    return {"decision": decision, "decided_by": decided_by, "checks": checks}
