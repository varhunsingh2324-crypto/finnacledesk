# Code generation plan — Module 2

## Step 1: Implement `split_into_rules()` in `build_index.py`
- [x] Use `re.finditer(RULE_ID_PATTERN, text)` to find all rule headings
- [x] Extract rule_id (group 1) and title (group 2) from each match
- [x] Slice text from end of current heading to start of next heading (or end of text)
- [x] Strip whitespace from each rule's body text
- [x] Build full_content as `f"{rule_id} {title}\n\n{text}"`
- [x] Return list of dicts with rule_id, title, text, full_content

## Step 2: Implement `search()` in `handbook_search.py`
- [x] Call `embed_question(question)` to get the query vector
- [x] Call `open_collection()` to get the Chroma collection
- [x] Query with `collection.query(query_embeddings=[vector], n_results=TOP_K)`
- [x] Extract results: ids, metadatas, distances from the query result
- [x] Build passage dicts with rule_id, title, text, source from metadata
- [x] Calculate score as `max(0.0, 1.0 - distance)` for each passage
- [x] Return list of passages (already sorted best-first by Chroma)

## Step 3: Implement `found_rule_ids()` in `handbook_search.py`
- [x] Extract all rule IDs from reply using `RULE_ID.findall(reply)`
- [x] Build a set of passage rule IDs for fast lookup
- [x] Filter reply IDs to only those in passages, preserving order
- [x] Return the filtered list (order = first mention in reply)

## Step 4: Run tests and verify
- [x] Run `uv run pytest tests/test_module2.py` — all tests pass
- [x] Run `uv run build_index.py` — ends with "Rules indexed: 12"
- [x] Run `uv run ask.py "What is my meal limit?" --as E012` — cites FIN-001
- [x] Run `uv run ask.py "What does rule FIN-099 say?" --as E012` — no FIN-099 citation
- [x] Run `uv run check.py` — all checks pass
- [x] Test chat endpoint with `curl` or test client
