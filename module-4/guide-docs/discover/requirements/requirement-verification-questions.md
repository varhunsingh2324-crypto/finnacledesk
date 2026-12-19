# Module 4: requirement questions

Built with Claude Code. The answers are the student guide's suggested answers (page 04, Stop 1).

1. How is the claim's age worked out?
[Answer]: Today (the course date) minus the expense date: 30 days passes, 31 fails and is refused under FIN-003.

2. How are vendor names compared for duplicates?
[Answer]: Change both names to capitals and remove extra spaces before comparing them. Build a set of (vendor, date) pairs once from the earlier claims, and look each new claim up in it.

3. Are all three rules always checked?
[Answer]: Yes, record all three checks. If a claim is both a duplicate and late, refuse it under FIN-008.

4. When does a claim go to the manager?
[Answer]: A claim over the meal limit goes to manager_review, and so does a claim from a grade that has no limit on the rule card. Neither is ever approved. A claim exactly at the limit passes, and one rupee over goes to the manager.

5. What should each check's description say?
[Answer]: What was compared, in plain words, with amounts as whole rupees with commas, for example "₹1,200 against the grade 3 limit of ₹2,500".

6. What is decided_by when all three rules pass?
[Answer]: AUTO-001.
