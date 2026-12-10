# Lab: retrieval for business knowledge

Let the assistant answer from the lab's fictional IT knowledge base (`kb/`), citing the article it used.

```bash
python check_direct.py "How do I reset my password?"   # no retrieval: a confident answer with a made-up address, and no source
python index.py                                         # split articles into chunks at their headings, remember where each came from
python rag.py "How do I reset my password?"             # best 3 chunks -> the model, answer only from them, cite; check the citation
python rag.py "How do I book a meeting room?"           # nothing retrieved: don't ask the model; log the gap
```

- **Chunking**: one chunk per heading, so an answer comes with the section it's from. Keep the article id on every chunk.
- **Citations**: the answer must cite an article that was actually retrieved; otherwise it's flagged.
- **Keeping it current**: `rag.py` warns when an article is newer than the index. Rebuild the index whenever articles change (on a schedule, or when they're saved).
- **Gaps**: questions with no article go to `gaps.log` for whoever owns the knowledge base.

Retrieval here is simple keyword scoring, which is enough for ten articles. For thousands, use full-text search or embeddings (vector search), and measure which works better on your questions.

The model is **lab-mimic**, the lab's scripted stand-in (`lab_mimic.py`). For a real one: Ollama (ollama.com), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai); set `MODEL_URL` and `MODEL`.
