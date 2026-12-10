# Lab: human-in-the-loop approvals

Every write action the assistant proposes waits for a person to approve it in the chat channel.

```bash
python resolver_v1.py 528                                   # the assistant may write: it comments and resolves, by itself, with the wrong article
APPROVAL_MINUTES=2 uvicorn approvals:app --port 8900 &      # the gate: holds the only account that can write
python resolver.py 528                                      # reads run; writes are only proposed, as one change set
python click_chat.py <id> reject ana.ruiz                   # a person decides, from the message in #it-ops
```

**Draft vs act:** the assistant (`resolver.py`) has no write credentials at all. Only the approval service can write, and only after a person approves.

**Showing evidence:** the chat message shows the ticket, every proposed change in full, and the article it's based on, so the approver can judge it without opening anything.

**The gate:** one change set per run (all or nothing); links signed per approver (a forged link gets 403); a second click gets 409; no answer within the time limit means nothing happens (`expired`), and chat is told. Every decision is in `approvals.db`.

The model is **lab-mimic**, the lab's scripted stand-in (`lab_mimic.py`). For a real one: Ollama (ollama.com), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai), with a model that supports tool calling.
