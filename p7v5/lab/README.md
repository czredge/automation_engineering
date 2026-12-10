# Lab: agents, planning, tools and limits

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
