# Requirements — Module 2: RAG over the handbook

## Goal

The desk answers Finance questions using rules from the company handbook, not from Gemini's pre-trained memory. Every answer cites only the rules that the search actually found, so the finance team can verify them. A rule ID that Gemini invents (such as FIN-099) is never shown as a source.

## Functional requirements

### FR1 — Split the handbook into rule passages

`split_into_rules(text)` in `build_index.py` splits the cleaned handbook into 12 passages, one per rule. Each passage is a dict with:
- `rule_id`: the ID matched by `RULE_ID_PATTERN` (e.g., "FIN-001")
- `title`: the title from the same heading (e.g., "Meals")
- `text`: the rule's body, from the end of its heading to the start of the next heading (or end of file)
- `full_content`: the string that gets embedded: `f"{rule_id} {title}\n\n{text}"`

The function uses `re.finditer(RULE_ID_PATTERN, text)` on the cleaned text and slices by match positions.

### FR2 — Search the handbook by semantic similarity

`search(question)` in `handbook_search.py` returns the TOP_K (5) handbook passages closest to the question, sorted best-first. Each passage is a dict with the metadata from Chroma (`rule_id`, `title`, `text`, `source`) plus a `score` from 0 to 1, where 1 is an exact semantic match and 0 is completely unrelated.

The score is `max(0.0, 1.0 - distance)`, where distance is the cosine distance from Chroma. The function calls `embed_question()` to turn the question into a vector, `open_collection()` to get the Chroma collection, then `collection.query()` with the question vector.

### FR3 — Filter to only real rule IDs

`found_rule_ids(reply, passages)` in `handbook_search.py` returns the rule IDs that both appear in the reply AND are in the passages list, in the order the reply first mentions them. A rule ID the search never found is never in this list, even if Gemini names it.

The function uses the `RULE_ID` regex to find all IDs in the reply, then filters to only those present in `passages`, preserving order.

## Guardrails

**G1 — Never show a hallucinated rule ID as a source.** `handler.py` builds the citations list only from the IDs `found_rule_ids()` returns, which are guaranteed to be in the passages the search found.

**G2 — The handbook structure is never corrupted.** `split_into_rules()` stops each rule's text at the next heading, so no rule swallows the next one. This is verified by checking that FIN-001's text contains "2,500" (its own limit) but not "FIN-003" (the next rule's ID).

**G3 — Scores are always valid.** The score is clamped to [0, 1] by the `max(0.0, 1.0 - distance)` formula, so it never goes negative or above 1.

## Testing

- **FR1:** `test_the_handbook_splits_into_its_12_rules()` checks 12 unique rule IDs. `test_each_rule_has_its_id_title_and_text()` checks FIN-001's fields.
- **FR2:** `test_the_closest_rule_comes_first()` checks the best match (fake index with known vectors). `test_passages_are_best_first_with_all_their_fields()` checks sorting, score range, and all fields.
- **FR3:** `test_only_rule_ids_the_search_found_are_kept()` and `test_a_made_up_rule_is_never_shown_as_a_source()` check filtering.
- **Integration:** `uv run build_index.py` ends with "Rules indexed: 12". `uv run ask.py` commands check real citations.
- **G1:** `test_a_made_up_rule_is_never_shown_as_a_source()` confirms FIN-099 (not found) is not cited.
- **G2:** The FIN-001 test checks the text boundaries.
- **G3:** The passages test checks `0.0 <= s <= 1.0` for all scores.
