# P7-V5 · Agents: Planning, Tools and Limits

Stage 7 · AI Integration · Lesson 68 of 88

*An agent decides its own next step: look up the ticket, search the knowledge base, write a draft. Give it limits and watch them work: a search that repeats until the step limit stops it, and a slow model stopped by the timeout. Then build the same job without an agent, and see why that's often the better choice.*

**Video:** this lesson's video is linked from chapter P7-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build an agent that drafts a ticket resolution in at most five steps, and log each step.

## Before you start

**Builds on:** P2-V16 (workflows and agents), P7-V2 (tool calling), P7-V4 (the knowledge base)

**Before you start:** Lab folder `p7v5`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`agent.py`](agent.py)
- [`kb_search.py`](kb_search.py)
- [`lab_mimic.py`](lab_mimic.py)
- [`larkfield.py`](larkfield.py)
- [`model.py`](model.py)
- [`pipeline.py`](pipeline.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Give the agent two read-only tools (look up a ticket, search the knowledge base), and three limits: steps, total time, and each model call. When a limit is hit, it stops and hands over to a person.
3. Run it on a ticket with an article, and on one without: 
```
python agent.py 512
python agent.py 501
cat steps.jsonl
```
4. Run it on five tickets in all, including one with the model slowed down: set a delay with lab-mimic's `/_lab/faults` endpoint (`{"delay_ms": …}`).
5. Build the same job as a fixed pipeline, and run it on the same tickets: 
```
python pipeline.py 512
```
6. Compare the two in a small table: drafts, handovers, model calls, total time, and wrong articles. Write which one you'd run in production, and why.

## You're done when

- [ ] Every step is in `steps.jsonl`: run, ticket, step, action, detail, time.
- [ ] The ticket with no article, and the slowed model, each end with a handover to a person.
- [ ] Your table compares the agent and the pipeline on the same five tickets.

## If it doesn't work

- **The agent keeps searching the same thing.** That's expected for ticket 501, which has no article: the step limit must stop it and hand over.
- **`kb_search.py` can't open the index.** It looks for P7-V4's `index.json` at a fixed path. Change the path to where yours is.

## About this kit

An agent that drafts a resolution for a ticket in at most five steps, logging each one; and the same job as a fixed pipeline.

```bash
python agent.py 512        # look up, search the knowledge base, draft: 3 steps
python agent.py 501        # no article exists: it keeps searching the same thing until the 5-step limit stops it
python pipeline.py 512     # the same job in fixed steps: one model call, predictable, cheaper
cat steps.jsonl            # one line per step: run, ticket, step, action, detail, time
```

**Limits that every agent needs:** a step limit, a time limit (in total and per model call), read-only tools unless a person approves (next lesson), and a log of every step. When a limit is hit, the agent stops and a person takes over: it never just carries on.

**When not to use an agent:** if the steps are always the same, write them in code and use the model for the one step that needs language (here: writing the draft). Use an agent when the next step really depends on what the last one found.

It needs the index from the retrieval lesson (`/srv/auto-lab/work/rag/index.json`; change the path in `kb_search.py`).

The model is **lab-mimic**, the lab's scripted stand-in (`lab_mimic.py`); its repeated search is scripted. For a real one: Ollama (ollama.com), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai), with a model that supports tool calling.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v4](../p7v4/) · [All lessons](../README.md) · [p7v6 →](../p7v6/)
