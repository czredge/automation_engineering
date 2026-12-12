# Worksheet: AI ticket triage assistant

**Project:** connect an AI assistant to the ticketing system: it finds the records, drafts an update, waits for approval, and logs every action.

1. Draw the flow: which steps does code run, and which two does the model decide? Where do the credentials live?
2. Build the read-only MCP server, and the assistant on top of it. Every step writes one audit line.
3. Send proposed changes for approval with the evidence. Prove the assistant's own code has no write access.
4. Run your injection tests through the real assistant. Look at what was *blocked*, not just what passed: is any real answer being stopped?
5. Run the evaluation and set targets you can defend.
6. Write a check for each judging rule, and make sure each check can fail (try a write without approval in a test copy).
7. Record a short demo: one ticket from creation, to approval in chat, to the audit trail.

**Hand in:** code, MCP server, evaluation results, injection test output, an audit log sample, and the demo video.

**Judged on:** no write without approval · injection tests pass · accuracy target met · every action logged.
