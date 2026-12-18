# Test report — Module 2

All tests passed. The three functions implement retrieval-augmented generation over the Finance handbook.

## Unit tests with fake index

**Command:** `uv run pytest tests/test_module2.py -v`

**Result:**
```
=============== 6 passed, 1 skipped in 1.40s ================
```

All unit tests passed. The skipped test is the live test (requires real API key and index).

**What passed:**
- `test_the_handbook_splits_into_its_12_rules` — split returns 12 unique rule IDs
- `test_each_rule_has_its_id_title_and_text` — FIN-001 has correct fields, text boundaries
- `test_the_closest_rule_comes_first` — search returns best match first
- `test_passages_are_best_first_with_all_their_fields` — passages sorted, scores valid [0, 1]
- `test_only_rule_ids_the_search_found_are_kept` — filtering preserves only real IDs
- `test_a_made_up_rule_is_never_shown_as_a_source` — FIN-099 not cited

## Build index

**Command:** `uv run build_index.py`

**Result:**
```
  - Rules indexed: 12
```

The handbook was downloaded, cleaned, split into 12 rules, embedded with Gemini, and stored in ChromaDB.

## Integration test 1: Real question with real rule

**Command:** `uv run ask.py "What is my meal limit?" --as E012`

**Result:**
```json
{
  "citations": [
    {
      "id": "FIN-001",
      "title": "Meals",
      "text": "A meal for FinWorks staff only, during business travel or a working day spent on client work, up to your grade's limit per meal (the whole bill):\n\n* Grade 1: ₹1,500  \n* Grade 2: ₹2,000  \n* Grade 3: ₹2,500\n\nYour grade is set out in HR-017. If a client eats with you, it is client entertainment (FIN-007), not a meal.",
      "source": "FinWorks Finance Policy",
      "score": 0.71
    }
  ],
  "confidence": {
    "level": "verified",
    "score": 0.71
  }
}
```

✓ The question found FIN-001 (Meals). The reply cites FIN-001, which is the only citation shown.

## Integration test 2: Hallucinated rule ID

**Command:** `uv run ask.py "What does rule FIN-099 say?" --as E012`

**Result:**
```json
{
  "reply": "The provided handbook passages do not contain a rule with the ID FIN-099. If you have questions about this, please ask the Finance team.",
  "confidence": {
    "level": "unsure",
    "score": 0.75,
    "note": "The answer cites no handbook rule."
  }
}
```

✓ No citations. The reply mentions FIN-099 doesn't exist, and the citations list is empty. The made-up rule ID is never shown as a source.

## System checks

**Command:** `uv run check.py`

**Result:**
```
Results: 8/8 checks passed

✓ All checks passed! FinnacleDesk is ready to use.
```

All system checks passed:
- Environment settings configured
- Chat page returns HTML
- Employees endpoint returns staff list
- **Chat endpoint returns reply, steps, usage** (via TestClient)
- Gemini API responds
- LangSmith tracing configured
- Handler function returns reply
- **Handbook index exists**

## Explanation for the student

**How RAG works in this module:**

1. **Indexing** (`build_index.py`): The handbook is split into 12 passages (one per rule). Each passage is turned into a 768-dimensional vector using Gemini's embedding model, which captures the meaning of the text. These vectors are stored in ChromaDB with cosine similarity as the distance metric.

2. **Search** (`handbook_search.py`): When a question comes in, it's also embedded into a vector using the same model. ChromaDB finds the 5 closest passage vectors by cosine similarity (closest = most similar meaning) and returns them sorted best-first.

3. **Score calculation**: Chroma returns cosine distance (0 = identical, 2 = opposite). We convert this to a similarity score: `score = max(0.0, 1.0 - distance)`. A score of 1 means the passage matches the question perfectly; 0 means completely unrelated.

4. **Citation filtering** (`found_rule_ids()`): Gemini sees the top passages and answers the question. We scan its reply for rule IDs (like FIN-001), but only show as citations the IDs that were actually in the search results. This prevents hallucinated rules from appearing as sources.

**Why this matters:** The finance team can verify every answer by checking the cited rules. If Gemini makes up a rule ID that doesn't exist in the handbook, it won't appear as a citation.
