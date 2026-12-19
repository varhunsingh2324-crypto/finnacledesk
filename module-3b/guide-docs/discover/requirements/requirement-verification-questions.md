# Module 3b: requirement questions

Built with Claude Code. The answers are the student guide's suggested answers (page 03b, Stop 1).

1. How strict is the staff ID pattern?
[Answer]: The letter E, in capitals or not, followed by three or four digits, as a whole word.

2. What tone for the refusal?
[Answer]: Title "Only your own claims", reason "You can only see your own expense claims. Other employees' claims are private." Don't repeat the other person's ID.

3. What happens at 4 AI calls?
[Answer]: Stop, even if there is no reply yet. The given handler.py turns an empty reply into "Please contact the Finance team".

4. What does the agent's state keep?
[Answer]: The conversation, the counters, the steps, the tool results and the reply, built up step by step.

5. What if a tool fails?
[Answer]: Tell the model. The given tool_reply() and tool_step() already handle a failed tool.

6. When does the edge go back to the model?
[Answer]: The model step counts the AI calls. The edge right after it only reads that count: go to the tool step if the model asked for tools and fewer than 4 calls have been made, otherwise end. After the tool step, always go back to the model.

7. A message with several staff IDs?
[Answer]: Refuse it if any staff ID in it is not the asker's own.

8. Should the agent remember earlier messages?
[Answer]: No, not in this module.
