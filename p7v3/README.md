# P7-V3 · Connecting AI with the Model Context Protocol

Stage 7 · AI Integration · Lesson 66 of 88

*Instead of wiring tools into every AI app, put them behind an MCP server: one place that holds the credentials, offers read-only tools and a resource, and checks every call. Build one for the help desk, connect the assistant to it, and see what the trace shows when the model asks a poor question of a good tool.*

**Video:** this lesson's video is linked from chapter P7-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build a small MCP server that exposes the lab ticketing API with read-only tools.

## Before you start

**Builds on:** P7-V2 (tool calling), P4-V6 (building an API), P6-V2 (read-only clients)

**Before you start:** Lab folder `p7v3`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`inspect_server.py`](inspect_server.py)
- [`lab_mimic.py`](lab_mimic.py)
- [`larkfield.py`](larkfield.py)
- [`mcp-client-config.json`](mcp-client-config.json)
- [`mcp_assistant.py`](mcp_assistant.py)
- [`model.py`](model.py)
- [`tickets_mcp.py`](tickets_mcp.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Write the server: at least two read-only tools with typed arguments and clear descriptions, and one resource. Give it its own read-only help desk account, and keep the credentials in the server only.
3. List the server's tools and resources from a client, and call each one: 
```
pip install mcp openai
python inspect_server.py
```
4. Connect the assistant, offering the model only read-only tools, and trace every call: 
```
python mcp_assistant.py "Find open tickets about printer"
```
5. Find a question where the model passes a poor argument, as the trace shows. Improve the tool description, and compare the two traces.

## You're done when

- [ ] The server offers two typed, read-only tools and a resource, and a client lists and calls them.
- [ ] The credentials live only in the server, with a read-only account.
- [ ] You have two traces: a poor argument, and the result after your change.

## If it doesn't work

- **`from mcp.server.mcpserver import MCPServer` fails.** You have the SDK 1.x. There, the class is `FastMCP` in `mcp.server.fastmcp`; the ideas are the same.
- **You're relying on `readOnlyHint` to keep it safe.** Annotations are hints from the server's author, not a boundary. The boundary is the account the server uses.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v2](../p7v2/) · [All lessons](../README.md) · [p7v4 →](../p7v4/)
