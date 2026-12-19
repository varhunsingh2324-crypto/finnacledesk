# Requirement verification questions — Module 2

## What I found before asking

**Code I read:**

- `build_index.py` — `RULE_ID_PATTERN` matches `### **FIN-001 Meals**` style headings. `split_into_rules()` must return a list of dicts with `rule_id`, `title`, `text`, `full_content`. The handbook has 12 such headings.
- `handbook_search.py` — `open_collection()` and `embed_question()` are given. `search()` must call both, run `collection.query()`, and return up to `TOP_K` (5) dicts sorted best-first. `found_rule_ids()` is plain Python.
- `handler.py` — passes `passages` from `search()` into Gemini's prompt, then calls `found_rule_ids(reply, passages)` and builds `citations` only from the returned IDs.
- `tests/test_module2.py` — 5 unit tests (1 live, skipped by default). Tests check: 12 rules, correct fields, closest rule first, scores 0–1, `found_rule_ids` filters made-up IDs.
- Handbook (`handbook/finance-policy.md`) — 12 `### **FIN-xxx / AUTO-xxx` headings, confirmed by counting.

**Assumptions I'm making (no question needed):**

A. `RULE_ID_PATTERN` is already compiled in `build_index.py`. I will use `re.finditer()` with it on the cleaned text, then slice by match spans to get each rule's body.

B. Chroma's `collection.query()` returns distances under `result["distances"][0]`. Score = `max(0.0, 1.0 - distance)`, clamped so it never goes below 0.

C. `found_rule_ids()` uses the `RULE_ID` regex already in `handbook_search.py` to scan the reply, then filters to only IDs present in `passages`, preserving first-mention order.

D. `chromadb 1.5.9` is pinned in `pyproject.toml` — I will not touch the pinned version.

---

## Questions

### Q1 — What to do when the handbook heading uses bold markers that `clean_markdown` leaves partially behind

The given `clean_markdown()` removes the bold markers from some heading patterns, but `RULE_ID_PATTERN` expects the form `### **FIN-001 Title**` (with the stars). Looking at the saved handbook, the headings are already in that form, so the pattern matches before `clean_markdown` strips them.

My plan: run `split_into_rules()` on the **cleaned** text (as `main()` does), and confirm `RULE_ID_PATTERN` still matches after cleaning. A quick check on the saved file shows it does: `clean_markdown` strips a different bold pattern (`### **FIN-001** Title`) that doesn't appear in the real handbook.

**Is this the right interpretation, or should I run the split before cleaning?**

- **A. Split after cleaning (as main() does) — recommended.** The pattern matches the cleaned text fine.
- B. Split before cleaning, then clean each rule's body separately.
- C. Other (please describe).

[Answer]: A

---

### Q2 — Score clamping

Cosine distance from Chroma is normally in [0, 2] (not [0, 1]) for the "cosine" space — a distance of 0 means identical, 2 means opposite. The rule says score = 1 − distance, kept between 0 and 1.

My plan: `score = max(0.0, 1.0 - distance)`. A distance > 1 (very dissimilar) gives 0 instead of negative.

**Is this right, or should I clip both ends (clamp to [0, 1] with `min(1.0, max(0.0, ...))`)?**

- **A. `max(0.0, 1.0 - distance)` — recommended.** Distance is never negative, so the upper clamp is not needed.
- B. `min(1.0, max(0.0, 1.0 - distance))` — clamp both ends to be safe.
- C. Other (please describe).

[Answer]: A
