# P7-V2 · Tool Calling

Stage 7 · AI Integration · Lesson 65 of 88

*Give a model one read-only tool, look up a ticket, and see what actually happens: an argument of the wrong type that crashes a naive loop, a bug in your own tool that the model reports as "ticket not found", and an answer that doesn't match what it looked up. Keep control in code, and trace every call.*

**Video:** this lesson's video is linked from chapter P7-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Give the model a read-only "look up ticket" tool, and trace each call it makes.

## Before you start

**Builds on:** P2-V16 (tool use and guardrails), P7-V1 (the model setup), P6-V2 (read-only clients)

**Before you start:** Lab folder `p7v2`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`ask_v1.py`](ask_v1.py)
- [`assistant.py`](assistant.py)
- [`lab_mimic.py`](lab_mimic.py)
- [`larkfield.py`](larkfield.py)
- [`model.py`](model.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Define the tool: name, description, and a strict argument schema. Run it with an account that can only read, and return only the fields the model needs.
3. Run the naive version, then the controlled one, which checks every call, sends errors back to the model, limits the rounds, and traces everything: 
```
python ask_v1.py "Who reported HD-530 and how urgent is it?"
python assistant.py "Who reported HD-530 and how urgent is it?"
cat trace.jsonl
```
4. Ask five questions, including one that asks it to change something. Read `trace.jsonl` next to each final answer, and show from the trace and the ticket that nothing changed.
5. Find one answer that doesn't match its trace.

## You're done when

- [ ] Every tool call is checked before it runs, and errors go back to the model instead of crashing.
- [ ] You have a trace for five questions, and the ticket it was asked to change is unchanged.
- [ ] You've found an answer that doesn't match its trace.

## If it doesn't work

- **The naive version crashes on `{"ticket_id": "HD-530"}`.** The model passed a string where a number is expected. Check arguments against the tool's schema, and tell the model what was wrong.
- **The answer says "I couldn't find that ticket".** Read the trace, not the answer: in the lesson's run, the cause was a bug in its own tool (`created`, not `created_at`).

## About this kit

Give the model a read-only "look up ticket" tool, and trace each call it makes.

The model asks; **your code decides**. A tool call is a request: check the tool exists, check the arguments against the tool's schema, run it with an account that can only read, limit the rounds, and log everything.

```bash
python ask_v1.py "Who reported HD-530 and how urgent is it?"    # runs whatever it's asked: crashes on {"ticket_id": "HD-530"}
python assistant.py "Who reported HD-530 and how urgent is it?" # checks arguments, tells the model what was wrong, traces it
cat trace.jsonl
```

The lab uses **lab-mimic**, a small scripted stand-in model (`lab_mimic.py`), scripted to make real mistakes such as passing "HD-530" where a number is expected. For a real model, set `MODEL_URL` and `MODEL` (see `model.py`): Ollama (ollama.com; pick a model its library marks as supporting *tools*), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai). Not every model supports tool calling.

### What the video found (real)
- The first answer after a bad argument was "I couldn't find that ticket": the real cause was a bug in our own tool (a field called `created`, not `created_at`). The trace showed it; the answer didn't.
- Asked to close a ticket, it couldn't: there is no tool for that, and the client can only read. The ticket stayed open.
- Asked to compare three tickets, it looked up all three but answered about one. Check answers against the trace.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v1](../p7v1/) · [All lessons](../README.md) · [p7v3 →](../p7v3/)
