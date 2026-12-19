# Module 3b code generation plan

- [x] `guard.py`: `STAFF_ID = re.compile(r"\b[Ee]\d{3,4}\b")`; refuse if any match, upper-cased, differs from the asker's ID; return a copy of the fixed refusal (never the other ID).
- [x] `agent.py`: `AgentState` TypedDict with contents, tool_calls, reply, steps, ai_calls, the three token counts and tool_results.
- [x] `model_node`: calls `model_tools.call_model()` (looked up at call time, so the tests' fake model is used), appends Gemini's Content unchanged, adds 1 to ai_calls, adds the tokens, appends `ai_step()`, sets reply only when no tools were asked for.
- [x] `run_tools_node` (named so it can't clash with the imported `tool_step`): runs each requested tool with `model_tools.call_tool(..., asker_id)`, times it, appends `tool_step()`, keeps `{"name", "data"}`, and adds `tool_reply()` to the conversation; a failed tool is passed to the model as an error.
- [x] `after_model` edge: reads state only; "tools" if tools were asked for and ai_calls < 4, else END. The tool step always goes back to the model.
- [x] `answer()`: list the tools, build and `ainvoke` the graph from the employee's message, return the documented dict.
- [x] Run the tests, the three ask.py checks, the chat-page route and check.py.
