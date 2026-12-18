# Requirements - Module 1: The Gemini Call

## Goal
Implement `call_gemini(message_text, system_instruction)` to send a user's question to Google's Gemini API, handle temporary failures with automatic retries, and return the AI's answer with accurate token counts for cost tracking.

## Functional Requirements

### FR1: Call Gemini API with message and system instruction
The function must create a Gemini client using the API key from the `GEMINI_API_KEY` environment variable, then call `generate_content()` with:
- `model`: the predefined `MODEL_NAME` constant (`gemini-3.5-flash-lite`)
- `contents`: the user's message text
- `config`: a `GenerateContentConfig` with the system instruction

**Test:** The locked test `test_it_sends_the_question_and_the_instruction` verifies that the model name, message text, and system instruction are all sent correctly.

---

### FR2: Return the AI's answer text
The function must extract the answer from the response's `text` attribute and return it in a dict with key `reply`. If the response has no text, return an empty string `""`.

**Test:** The locked test `test_it_returns_the_answer` checks that `call_gemini()["reply"]` equals the text from Gemini's response.

---

### FR3: Return real token counts from the response
The function must read three counts from the response's `usage_metadata` and return them in a dict with key `usage_metadata`:
- `input_tokens` (from Gemini's `prompt_token_count`)
- `output_tokens` (from Gemini's `candidates_token_count`)  
- `total_tokens` (from Gemini's `total_token_count`)

These numbers are never estimated or made up; they come directly from Gemini's response so LangSmith can calculate the real cost.

**Test:** The locked test `test_it_returns_the_real_token_counts` verifies the dict has exactly these three keys with the counts from the response's `usage_metadata`.

---

### FR4: Retry failed calls up to 3 attempts total
If `generate_content()` raises any exception (network error, API overload, etc.), the function must retry with exponential backoff:
- Attempt 1: immediate
- Wait ~1 second, then attempt 2
- Wait ~2 seconds, then attempt 3
- If all 3 fail, raise `GeminiAPIError` with a short message like "Failed after 3 attempts"

The retry uses tenacity's `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))`.

**Test:** The locked test `test_a_failure_is_retried` checks that one failure is followed by a successful second attempt. The test `test_it_gives_up_after_three_attempts` confirms that three consecutive failures result in `GeminiAPIError` and exactly 3 call attempts.

---

### FR5: Return total duration including retries
The function must measure the wall-clock time from entry to exit (including all retry waits) and return it in seconds as the `duration` key. This shows employees how long they actually waited.

**Test:** The locked test `test_it_reports_how_long_the_call_took` verifies that `duration` is a number >= 0.

---

### FR6: Keep the traceable decorator and existing imports
The existing `@traceable` decorator above `call_gemini()` must stay unchanged. It sends call metadata (model, tokens, cost) to LangSmith for observability. All imports and constants (`MODEL_NAME`, `GeminiAPIError`) remain as given.

**Test:** Manual check that the `@traceable` line is unchanged. The locked tests use a fake client that works with the existing imports.

---

## Guardrails

### G1: API key security
The API key is read from `.env` via `os.getenv("GEMINI_API_KEY")` and is never logged, printed, or written to any file. At Finish, the key check on staged files (`git diff --cached --name-only | xargs grep -lsE "AIza[0-9A-Za-z_-]{30}|lsv2_[a-z]{2}_"`) must find nothing.

**How code enforces:** The key is passed directly to `genai.Client(api_key=...)` with no intermediate logging. No `print()`, `logger.info()` or file write touches the key variable.

**Test:** The key check command at Finish, plus manual review of the code.

---

### G2: No logging during retries
The function does not log individual retry attempts. Handler-level logging is sufficient. This prevents log spam during intermittent API issues.

**How code enforces:** No `logger.info()` or `logger.debug()` calls inside the retry loop.

**Test:** Code review and no unexpected log lines during test runs.

---

### G3: Only gemini_client.py changes
No changes to the given files (`handler.py`, `main.py`, `ask.py`, `check.py`, `ui/`) or the locked test file `tests/test_module1.py`. This ensures the existing desk and tests remain valid.

**How code enforces:** Only the body of `call_gemini()` in `gemini_client.py` is implemented; all other files are read-only for this module.

**Test:** `git status` before commit shows only `gemini_client.py` changed (or one new test file if added).

---

## How Each Requirement Will Be Tested

1. **FR1-FR3, FR6:** `uv run pytest tests/test_module1.py` runs six locked tests. All must pass (the live test is skipped unless `RUN_LIVE=1`).

2. **FR4:** The locked tests `test_a_failure_is_retried` and `test_it_gives_up_after_three_attempts` verify retry behavior with a fake client that fails on demand.

3. **FR5:** The locked test `test_it_reports_how_long_the_call_took` checks the `duration` field.

4. **Integration:** `uv run ask.py "What is FinnacleDesk?" --as E012` must print a reply with real token counts > 0 in the `usage` section.

5. **Full system:** `uv run check.py` runs seven checks including environment settings, endpoints, Gemini API, LangSmith tracing, and handler function. All must pass.

6. **G1:** The key check at Finish ensures no API key is in staged files.

7. **G2:** Manual code review confirms no retry logging.

8. **G3:** `git status` before commit shows only `gemini_client.py` modified.
