# P7-V3 · Connecting AI with the Model Context Protocol

**Stage 7: AI Integration** · Lesson 66 of 88

> Instead of wiring tools into every AI app, put them behind an MCP server: one place that holds the credentials, offers read-only tools and a resource, and checks every call. Build one for the help desk, connect the assistant to it, and see what the trace shows when the model asks a poor question of a good tool.

## Goal

Explain the Model Context Protocol's tools and resources, build an MCP server for the help desk with typed read-only tools and a resource, inspect it from a client, connect an assistant to it, and place the real permission boundary.

## Before you start

- **Builds on:** P7-V2 (tool calling), P4-V6 (building an API), P6-V2 (read-only clients)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Build a small MCP server that exposes the lab ticketing API with read-only tools.**

Give it at least two typed tools and a resource, and its own read-only account. List what it offers from a client, and call each tool. Then connect your assistant to it, and find one question where the trace shows a poor argument.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `inspect_server.py`, `lab_mimic.py`, `larkfield.py`, `mcp-client-config.json`, `mcp_assistant.py`, `model.py`, `README.md`, `tickets_mcp.py`, `WORKSHEET.md`.

## Lab walkthrough

The lesson used the MCP Python SDK 2.x and its `MCPServer` class; in 1.x, the same class was `FastMCP` in `mcp.server.fastmcp`, and the ideas are the same. The "printer are open" search argument is the stand-in's scripted mistake; real models make similar ones, and only the trace shows them. For a real model, use Ollama, llama.cpp's server or LM Studio with a model that supports tool calling.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V2](../p7v2/) · [All lessons](../README.md) · [P7-V4 →](../p7v4/)
