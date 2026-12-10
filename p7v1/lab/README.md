# Lab: structured output from AI models

Make a model classify tickets into a fixed schema, and reject any reply that breaks it.

## The model: a small mimic for the lab, or a real one

The lab runs **lab-mimic** (`lab_mimic.py`), a small *scripted* stand-in. It speaks the same OpenAI-compatible API as real local model servers, but it doesn't understand language: it follows simple rules, and it's scripted to make the mistakes real models make (prose around the JSON, values outside the list, missing fields). Use it to build and test the code; use a real model to see real behaviour.

To use a real model on your own machine, change two settings in `model.py` (or the environment):

| Option | Where to get it | `MODEL_URL` |
|---|---|---|
| **Ollama** | ollama.com: install it, then `ollama pull` a small instruction model that supports tool calling (its library marks these as *tools*) | `http://localhost:11434/v1` |
| **llama.cpp** (`llama-server`) | github.com/ggml-org/llama.cpp, with a GGUF model file from huggingface.co (search "GGUF" and "Instruct") | `http://localhost:8080/v1` |
| **LM Studio** | lmstudio.ai: download a model in the app, start its local server | `http://localhost:1234/v1` |

`MODEL` is the model's name as the server lists it (`curl $MODEL_URL/models`). A 1–4 billion parameter instruction model runs on an ordinary laptop's CPU; bigger ones follow instructions better. Check each model's licence before using it at work.

## Run

```bash
python classify_v1.py        # trusts the reply: crashes on the first one that isn't pure JSON
python classify_v2.py        # validates against schema.json and counts what fails, and why
python classify.py           # allowed values in the prompt, validation, one retry with the error, then a person
python classify.py --structured   # asks the server to force the schema (json_schema / Ollama "format" / llama.cpp grammar)
python valid_not_right.py    # valid JSON can still be the wrong answer
```
Every raw reply goes to `replies.jsonl`, so you can see what the model actually said.
