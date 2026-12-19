# Module 3a: requirement questions

Built with Claude Code (the student moved from Kiro). The answers are the student guide's suggested answers (page 03a, Stop 1).

1. What should each claim contain?
[Answer]: Every column in data/expense_claims.csv.

2. How are dates written?
[Answer]: YYYY-MM-DD, as in the file.

3. "Newest first" by which date?
[Answer]: The expense date, so "my last claim" is the first one.

4. What about an empty "decided by" for a pending claim?
[Answer]: Keep it as an empty value. The tests check that every field is there.

5. What does the error say when there is no asker?
[Answer]: "No asker_id in request metadata" (the regression test looks for the word "asker").

6. Read the file on every call, or keep it in memory?
[Answer]: Read it on every call. The file is small, and the answer is always current.

7. Should the tool take inputs, such as an employee ID?
[Answer]: No inputs at all. The tool reads who is asking from _meta and returns only that person's claims.

8. An employee with no claims, or not in the file?
[Answer]: An empty list.

9. How are amounts written?
[Answer]: Whole numbers, as in the file, with no rupee sign.
