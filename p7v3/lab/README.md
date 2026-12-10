# Lab: connecting AI with the Model Context Protocol (MCP)

A small MCP server that exposes the lab help desk with read-only tools, and an assistant that uses it.

- **`tickets_mcp.py`**: the server. Two read-only tools (`get_ticket`, `search_tickets`) and one resource (`helpdesk://summary`). It holds the help desk credentials itself, with a read-only account; arguments are checked from the type hints.
- **`inspect_server.py`**: starts the server the way any client would, and lists what it offers.
- **`mcp_assistant.py`**: the assistant from the tool-calling lesson, now getting its tools from the server. Its own policy: offer the model only tools marked read-only, check the tool exists, limit the rounds, trace everything.
- **`mcp-client-config.json`**: the usual shape of the configuration that MCP-capable apps use to start a local server.

```bash
pip install mcp openai
python inspect_server.py
python mcp_assistant.py "Find open tickets about printer"
```

Written for the MCP Python SDK 2.x (`from mcp.server.mcpserver import MCPServer`; in 1.x the class was `FastMCP` in `mcp.server.fastmcp`).

**Annotations like `readOnlyHint` are hints from the server's author**, not a security boundary. The boundary is the account the server uses. Only connect servers you wrote or reviewed.

The model is **lab-mimic**, the lab's scripted stand-in (`lab_mimic.py`). For a real one: Ollama (ollama.com), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai), with a model that supports tool calling; set `MODEL_URL` and `MODEL`.
