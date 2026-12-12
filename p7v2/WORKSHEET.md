# Worksheet: tool calling

**Task:** give the model a read-only "look up ticket" tool and trace each call it makes.

1. Define the tool: name, description, a strict argument schema.
2. Run the tool with a read-only account, and return only the fields the model needs.
3. Check every call: known tool, valid arguments. Send errors back to the model instead of crashing.
4. Limit the rounds. Trace every call: time, tool, arguments, outcome, error, size.
5. Ask five questions, including one that asks it to change something. Show from the trace and the ticket that nothing changed.
6. Find one answer that doesn't match its trace.

**Hand in:** your tool definition, the trace for the five questions, and the mismatch you found.
