# P7-V1 · Structured Output from AI Models

Stage 7 · AI Integration · Lesson 64 of 88

*Ask a model for JSON and it will usually give you JSON. Usually isn't good enough for an automation. Classify thirty help desk tickets, watch the replies break the way real models break, then add a schema, a retry, a human fallback and server-side structured output, and see why valid still isn't the same as right.*

**Video:** this lesson's video is linked from chapter P7-V1 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Make a local model classify tickets into a fixed schema, and reject any reply that breaks it.

## Before you start

**Builds on:** P2-V14 (structured output), P4-V3 (JSON Schema)

**Before you start:** Lab folder `p7v1`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`classify.py`](classify.py)
- [`classify_v1.py`](classify_v1.py)
- [`classify_v2.py`](classify_v2.py)
- [`incoming.jsonl`](incoming.jsonl)
- [`lab_mimic.py`](lab_mimic.py)
- [`model.py`](model.py)
- [`schema.json`](schema.json)
- [`show_reply.py`](show_reply.py)
- [`valid_not_right.py`](valid_not_right.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Write the schema: the fields, the allowed values, and what's required.
3. Run the version that trusts the reply, then the one that validates every reply and counts failures by kind: 
```
python classify_v1.py
python classify_v2.py
```
4. Put the allowed values in the prompt, retry once with the validation error, and send what still fails to a person. Then ask the server to force the schema: 
```
python classify.py
python classify.py --structured
```
5. Compare the valid answers with what a person would say for at least 10 tickets, and list the ones that are valid but wrong: 
```
python valid_not_right.py
```
6. If you can, repeat steps 3 to 5 with a real local model, and compare the counts. Every raw reply is in `replies.jsonl`.

## You're done when

- [ ] Every reply is validated, and you have failure counts by kind, before and after the retry.
- [ ] What still fails after one retry goes to a person, not into the system.
- [ ] You've listed the answers that are valid but wrong.

## If it doesn't work

- **The first classifier crashes on a reply.** The reply wasn't pure JSON: prose around it. That's why every reply is validated before use.
- **Nothing answers on port 8800.** lab-mimic isn't running. Start it, or point `MODEL_URL` at your real model server.
- **A real model makes these mistakes less often.** That's expected; the rate changes from model to model. Measure yours with the same counts.

## About this kit

Make a model classify tickets into a fixed schema, and reject any reply that breaks it.

### The model: a small mimic for the lab, or a real one

The lab runs **lab-mimic** (`lab_mimic.py`), a small *scripted* stand-in. It speaks the same OpenAI-compatible API as real local model servers, but it doesn't understand language: it follows simple rules, and it's scripted to make the mistakes real models make (prose around the JSON, values outside the list, missing fields). Use it to build and test the code; use a real model to see real behaviour.

To use a real model on your own machine, change two settings in `model.py` (or the environment):

| Option | Where to get it | `MODEL_URL` |
|---|---|---|
| **Ollama** | ollama.com: install it, then `ollama pull` a small instruction model that supports tool calling (its library marks these as *tools*) | `http://localhost:11434/v1` |
| **llama.cpp** (`llama-server`) | github.com/ggml-org/llama.cpp, with a GGUF model file from huggingface.co (search "GGUF" and "Instruct") | `http://localhost:8080/v1` |
| **LM Studio** | lmstudio.ai: download a model in the app, start its local server | `http://localhost:1234/v1` |

`MODEL` is the model's name as the server lists it (`curl $MODEL_URL/models`). A 1–4 billion parameter instruction model runs on an ordinary laptop's CPU; bigger ones follow instructions better. Check each model's licence before using it at work.

### Run

```bash
python classify_v1.py        # trusts the reply: crashes on the first one that isn't pure JSON
python classify_v2.py        # validates against schema.json and counts what fails, and why
python classify.py           # allowed values in the prompt, validation, one retry with the error, then a person
python classify.py --structured   # asks the server to force the schema (json_schema / Ollama "format" / llama.cpp grammar)
python valid_not_right.py    # valid JSON can still be the wrong answer
```
Every raw reply goes to `replies.jsonl`, so you can see what the model actually said.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p6v7](../p6v7/) · [All lessons](../README.md) · [p7v2 →](../p7v2/)
