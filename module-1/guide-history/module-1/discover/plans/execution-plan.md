# Execution Plan - Module 1

## Files to Change

### 1. `gemini_client.py` (modify)
Fill the body of `call_gemini(message_text, system_instruction)` function with:
- Time tracking wrapper to measure total duration
- Gemini client creation with API key from environment
- Inner function decorated with tenacity retry logic
- Call to `generate_content()` with model, contents, and config
- Token count extraction and mapping from response
- Return dict with reply, usage_metadata, and duration
- Exception handling to raise `GeminiAPIError` after retries exhausted

**Why:** This is the only file that needs changes for Module 1. All other files are given and working.

---

## Tests to Write

**None.** The locked test file `tests/test_module1.py` already has 6 tests covering all requirements:
- `test_it_returns_the_answer`: verifies reply text
- `test_it_returns_the_real_token_counts`: verifies token count extraction
- `test_it_sends_the_question_and_the_instruction`: verifies API call parameters
- `test_it_reports_how_long_the_call_took`: verifies duration measurement
- `test_a_failure_is_retried`: verifies retry on failure
- `test_it_gives_up_after_three_attempts`: verifies max 3 attempts and GeminiAPIError

If I want to add extra tests, I can create a new file (not required).

---

## Tests to Run

After implementation:
1. `uv run pytest tests/test_module1.py` - all 6 tests pass (live test skipped)
2. `uv run ask.py "What is FinnacleDesk?" --as E012` - prints reply with token counts > 0
3. `uv run check.py` - all 7 checks pass

---

## What I Will NOT Do

- ❌ Change any given files (`handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`, `tests/test_module1.py`)
- ❌ Modify the `@traceable` decorator or imports in `gemini_client.py`
- ❌ Add logging during retries
- ❌ Change library versions in `pyproject.toml`
- ❌ Create complex abstractions or extra features beyond the requirements
- ❌ Touch or search the `.env` file

---

## Implementation Approach

The implementation follows a simple pattern:
1. **Outer wrapper** captures start time for duration measurement
2. **Inner function** with `@retry` decorator handles the Gemini API call
3. **Call Gemini** using the specified client and method signature
4. **Extract data** from response (text and token counts)
5. **Map fields** to match the required dict structure
6. **Calculate duration** and return complete dict
7. **Error handling** lets tenacity retry, then wraps final failure in `GeminiAPIError`

This keeps the function focused on one task: reliably calling Gemini and reporting accurate results.
