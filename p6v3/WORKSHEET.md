# Worksheet: audit logs for automations

**Task:** add structured audit logs to every action, and answer "who changed this account?" in one query.

1. Pick an account your automations changed. Try to answer: which automation, for whom, and why? Write down how long it took and what you had to guess.
2. Decide your fields: who, for whom, why (request id and reason), what (before and after), when, result.
3. Make every automation send them. Include scripts people run by hand.
4. Run `coverage.py`. Fix everything it lists, then run it again (check that you deployed what you changed).
5. Answer the question from step 1 with one query, and follow the request id into the automation's own log.
6. Write a retention policy (how long live, how long archived, where), and run the archive once. Show the checksum.

**Hand in:** before and after answers to step 1, the coverage output, the one query, and your retention policy.
