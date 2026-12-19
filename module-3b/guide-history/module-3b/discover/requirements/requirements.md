# Module 3b requirements: the guard and the agent

**Goal:** the desk answers with tools: the model chooses `search_handbook` or `get_my_expense_claims`, the desk runs it, and the model answers from the result.

## Functional requirements (each with its test)
1. `refusal_for()` refuses any message naming a staff ID (`\b[Ee]\d{3,4}\b`) other than the asker's, with the title "Only your own claims". *Tests:* `test_the_guard_refuses_another_employees_id` (E012, e012, E013).
2. No ID, or the asker's own ID in either case, is let through. *Test:* `test_the_guard_lets_through_no_id_or_the_askers_own`.
3. `answer()` is a LangGraph `StateGraph`: model step, tool step, and a routing edge. *Test:* `test_the_agent_calls_the_tool_then_answers`.
4. Steps come in the order they happened; tokens are summed over AI calls. *Tests:* `test_the_steps_are_in_the_order_they_happened`, `test_the_tokens_are_added_up`.
5. Two chat-page messages in a row each get a fresh MCP connection. *Test:* `test_two_messages_in_a_row_through_the_chat_page`.

## Guardrails
- **The refusal happens in code, before any AI call or tool call.** handler.py calls the guard first. *Test:* `test_a_refused_message_makes_no_ai_call_and_no_tool_call`.
- **At most 4 AI calls per message** (`MAX_AI_CALLS`). The model step counts; the edge after it ends the loop. *Test:* `test_the_agent_stops_after_four_ai_calls`.
- **State changes only inside the steps;** the edge only chooses where to go.
- The model only through `call_model()`, tools only through `call_tool()`; `langgraph` stays 1.2.16.
