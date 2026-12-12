# Worksheet: MCP

**Task:** build a small MCP server that exposes the lab ticketing API with read-only tools.

1. Write the server: at least two read-only tools with typed arguments and clear descriptions, and one resource.
2. Give the server its own read-only account. Show that it is the only place the credentials live.
3. List the server's tools and resources from a client. Call each one.
4. Connect your assistant to it, offering the model only read-only tools. Trace every call.
5. Find a question where the model passes a poor argument (the trace shows it). Rephrase or improve the tool description, and compare.

**Hand in:** the server code, the listing from step 3, and two traces from step 5.
