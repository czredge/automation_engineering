# Lab: tool calling

Give the model a read-only "look up ticket" tool, and trace each call it makes.

The model asks; **your code decides**. A tool call is a request: check the tool exists, check the arguments against the tool's schema, run it with an account that can only read, limit the rounds, and log everything.

```bash
python ask_v1.py "Who reported HD-530 and how urgent is it?"    # runs whatever it's asked: crashes on {"ticket_id": "HD-530"}
python assistant.py "Who reported HD-530 and how urgent is it?" # checks arguments, tells the model what was wrong, traces it
cat trace.jsonl
```

The lab uses **lab-mimic**, a small scripted stand-in model (`lab_mimic.py`), scripted to make real mistakes such as passing "HD-530" where a number is expected. For a real model, set `MODEL_URL` and `MODEL` (see `model.py`): Ollama (ollama.com; pick a model its library marks as supporting *tools*), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai). Not every model supports tool calling.

## What the video found (real)
- The first answer after a bad argument was "I couldn't find that ticket": the real cause was a bug in our own tool (a field called `created`, not `created_at`). The trace showed it; the answer didn't.
- Asked to close a ticket, it couldn't: there is no tool for that, and the client can only read. The ticket stayed open.
- Asked to compare three tickets, it looked up all three but answered about one. Check answers against the trace.
