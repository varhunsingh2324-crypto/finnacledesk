# Requirements Verification Questions - Module 1

## Question 1: Response handling when Gemini returns no text
When Gemini's response has no text content (empty or missing), what should the function return?

**A.** Return an empty string `""` for the reply field (Recommended)  
**B.** Return `None` for the reply field  
**C.** Raise an exception  
**D.** Other (please describe)

**Why A:** The docstring says "reply: the answer's text ("" if there is none)", and handler.py expects a string to avoid crashes.

[Answer]:A

---

## Question 2: Duration measurement across retries
The function must return "duration: the seconds the call took, including any retries". Should this be:

**A.** Total wall-clock time from function entry to exit, including all retry waits (Recommended)  
**B.** Only the sum of actual API call times, excluding waits between retries  
**C.** Time of the last successful attempt only  
**D.** Other (please describe)

**Why A:** "Including any retries" means the employee sees how long they actually waited, which is the wall-clock time.

[Answer]:A

---

## Question 3: Exceptions to retry
The tests show a `RuntimeError("503 The model is overloaded")` being retried. Should we retry:

**A.** All exceptions from `generate_content()` (Recommended)  
**B.** Only specific exception types (e.g., HTTP 5xx, rate limit errors)  
**C.** Check the exception message for certain keywords  
**D.** Other (please describe)

**Why A:** The docstring says "if a call fails" without qualification, the test uses a generic RuntimeError, and tenacity's default `@retry` retries all exceptions unless told otherwise.

[Answer]:A

---

## Question 4: Logging during retries
Should the function log retry attempts (e.g., "Retry attempt 2 after error...")?

**A.** Yes, log each retry at INFO level to help debug intermittent issues  
**B.** Yes, but only at DEBUG level  
**C.** No, stay silent during retries; only log the final failure (Recommended)  
**D.** Other (please describe)

**Why C:** The existing code logs at the handler level, not in the client. The tests don't expect logging, and tenacity will show retries if needed.

[Answer]:C

---

## Question 5: Final error message content
When all 3 attempts fail, what message should `GeminiAPIError` contain?

**A.** A short generic message like "Failed after 3 attempts" (Recommended)  
**B.** The last exception's full message  
**C.** A list of all three attempt errors  
**D.** Other (please describe)

**Why A:** The rule says "raise GeminiAPIError with a short message", handler.py shows a friendly reply to users, and the desk shouldn't leak internal error details.

[Answer]:A

---

## Question 6: Token count field names
The function must return `usage_metadata` with specific field names. The docstring says they should be `input_tokens`, `output_tokens`, `total_tokens`. The response from Gemini has `prompt_token_count`, `candidates_token_count`, `total_token_count`. Should I:

**A.** Map Gemini's names to the docstring's names as specified (Recommended)  
**B.** Use Gemini's original field names  
**C.** Include both sets of names  
**D.** Other (please describe)

**Why A:** The docstring explicitly specifies the return field names, handler.py reads `tokens["input_tokens"]` and `tokens["output_tokens"]`, and the test checks for the exact names.

[Answer]:A

---

## Assumptions

1. **API key validity:** I assume the API key in `.env` is valid and has quota. If it's missing or invalid, the first call will fail and after 3 retries the function will raise `GeminiAPIError`.

2. **Tenacity parameters:** I'll use `@retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=1, max=4))` as the rules describe. This means: attempt 1 (immediate), wait ~1s, attempt 2, wait ~2s, attempt 3, then give up.

3. **Response structure:** I assume `response.text` contains the answer text and `response.usage_metadata` has the three token count fields, as shown in the test's `FakeClient`.

4. **System instruction format:** The `types.GenerateContentConfig(system_instruction=system_instruction)` is the correct way to pass the instruction, as the test verifies.

5. **No conversation history:** Module 1 sends only the current message, not history. The handler loads history but doesn't pass it to `call_gemini()` yet (noted for Module 3).
