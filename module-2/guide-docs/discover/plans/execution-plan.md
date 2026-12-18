# Execution plan — Module 2

## Files to change

### 1. `build_index.py` — `split_into_rules()`
Fill the function that splits the cleaned handbook text into 12 rule dicts. Use `re.finditer(RULE_ID_PATTERN, text)` to find all headings, then slice the text by their positions to extract each rule's body.

**What changes:** Replace the `raise NotImplementedError` with the parsing logic.

### 2. `handbook_search.py` — `search()`
Fill the function that queries the Chroma index. Call `embed_question()` to get the query vector, `open_collection()` to get the Chroma collection, then `collection.query()`. Transform the results into dicts with `rule_id`, `title`, `text`, `source`, and `score`.

**What changes:** Replace the `raise NotImplementedError` with the search logic.

### 3. `handbook_search.py` — `found_rule_ids()`
Fill the function that scans the reply for rule IDs using the given `RULE_ID` regex, filters to only IDs present in the passages, and preserves first-mention order.

**What changes:** Replace the `raise NotImplementedError` with the filtering logic.

## Tests to write

No new test files. The locked test file `tests/test_module2.py` already has all the tests. I will run:
- `uv run pytest tests/test_module2.py` (unit tests with fake index)
- `uv run build_index.py` (integration: build real index)
- `uv run ask.py "What is my meal limit?" --as E012` (integration: query with citations)
- `uv run ask.py "What does rule FIN-099 say?" --as E012` (integration: hallucinated ID filtered)
- `uv run check.py` (all system checks)

## What I will not do

- Change any given function: `download_handbook()`, `clean_markdown()`, `embed_passages()`, `build_index()`, `open_collection()`, `embed_question()` in the two Python files.
- Change `handler.py`, `main.py`, `gemini_client.py`, `ask.py`, or anything in `ui/`.
- Change or add to the locked test file `tests/test_module2.py`.
- Change the pinned `chromadb==1.5.9` version in `pyproject.toml`.
- Build extra features like a web UI for search, additional indexes, or caching.
