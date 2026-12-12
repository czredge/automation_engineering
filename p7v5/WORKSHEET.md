# Worksheet: agents

**Task:** build an agent that drafts a ticket resolution in at most five steps, and log each step.

1. Give the agent two read-only tools: look up a ticket, search the knowledge base.
2. Add a step limit, a total time limit and a per-call timeout. When one is hit, stop and hand over to a person.
3. Log every step: run, step number, action, arguments, a short result, time taken.
4. Run it on five tickets, including one with no matching article, and one with the model slowed down.
5. Build the same job as a fixed pipeline. Compare model calls, time, and how predictable each is. Which would you put in production, and why?

**Hand in:** your step log, and a paragraph answering step 5.
