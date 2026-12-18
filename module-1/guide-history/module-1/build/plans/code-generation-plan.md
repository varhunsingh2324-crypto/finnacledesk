# Code Generation Plan - Module 1

## Implementation Steps

### Step 1: Set up timing and retry structure
- [x] Record start time using `time.time()` at function entry
- [x] Define inner function `_call_with_retry()` to hold the actual API call
- [x] Decorate inner function with `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))`

**Why:** The outer function measures total wall-clock time (including retry waits), while the inner function handles the retryable API call. Tenacity's decorator manages the retry logic automatically.

---

### Step 2: Create Gemini client and call API
- [x] Inside `_call_with_retry()`, create client: `genai.Client(api_key=os.getenv("GEMINI_API_KEY"))`
- [x] Build config: `config = types.GenerateContentConfig(system_instruction=system_instruction)`
- [x] Call API: `response = client.models.generate_content(model=MODEL_NAME, contents=message_text, config=config)`
- [x] Return the response object

**Why:** This follows the exact signature specified in the rules and verified by the locked test `test_it_sends_the_question_and_the_instruction`.

---

### Step 3: Extract and map response data
- [x] Try to call `_call_with_retry()` and catch exceptions
- [x] Extract reply text: `response.text` (use `getattr(response, 'text', '')` to handle missing text)
- [x] Extract usage metadata from `response.usage_metadata`
- [x] Map token fields to required names:
  - `prompt_token_count` → `input_tokens`
  - `candidates_token_count` → `output_tokens`
  - `total_token_count` → `total_tokens`

**Why:** The response structure uses different field names than what handler.py expects. The mapping ensures the returned dict matches the documented interface.

---

### Step 4: Handle retry exhaustion
- [x] Wrap the call in try/except
- [x] Catch any exception after retries are exhausted (tenacity will raise the last exception)
- [x] Raise `GeminiAPIError("Failed after 3 attempts")` with a short message

**Why:** After 3 failed attempts, tenacity stops retrying and raises the last exception. We catch it and convert to `GeminiAPIError` so handler.py can show a friendly message.

---

### Step 5: Calculate duration and return result
- [x] Record end time using `time.time()`
- [x] Calculate duration: `duration = end_time - start_time`
- [x] Return dict with three keys:
  - `reply`: the extracted text
  - `usage_metadata`: dict with `input_tokens`, `output_tokens`, `total_tokens`
  - `duration`: the total seconds

**Why:** This structure matches what handler.py expects and what the locked tests verify.

---

### Step 6: Verify no API key exposure
- [x] Review code to ensure no `print()`, `logger.info()`, or file writes touch the API key variable
- [x] The key is passed directly to `genai.Client()` with no intermediate operations

**Why:** Guardrail G1 requires the key stays secure and is never exposed.

---

## Code Structure

```
def call_gemini(message_text, system_instruction):
    start_time = time.time()
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(...))
    def _call_with_retry():
        # Create client and call API
        # Return response
    
    try:
        response = _call_with_retry()
        # Extract text and tokens
        # Map field names
    except Exception:
        raise GeminiAPIError("Failed after 3 attempts")
    
    duration = time.time() - start_time
    return {
        "reply": ...,
        "usage_metadata": {...},
        "duration": duration
    }
```

This structure keeps timing outside the retry loop (to measure total wait time) while letting tenacity handle the retry logic.
