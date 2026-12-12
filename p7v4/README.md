# P7-V4 · Retrieval for Business Knowledge

Stage 7 · AI Integration · Lesson 67 of 88

*Ask a model how to reset a password, and it confidently gives an address that doesn't exist. Make it answer from the company's own IT articles instead: chunk them, retrieve the best pieces, require a citation and check it, refuse when nothing matches, and catch the answer that went out of date the moment an article changed.*

**Video:** this lesson's video is linked from chapter P7-V4 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Let the assistant answer from the lab's fictional IT knowledge base, citing the article it used.

## Before you start

**Builds on:** P2-V15 (RAG), P7-V1 (validating output)

**Before you start:** Lab folder `p7v4`. Time: about 2–3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`ask_direct.py`](ask_direct.py)
- [`check_direct.py`](check_direct.py)
- [`index.py`](index.py)
- [`kb/KB-01.md`](kb/KB-01.md)
- [`kb/KB-02.md`](kb/KB-02.md)
- [`kb/KB-03.md`](kb/KB-03.md)
- [`kb/KB-04.md`](kb/KB-04.md)
- [`kb/KB-05.md`](kb/KB-05.md)
- [`kb/KB-06.md`](kb/KB-06.md)
- [`kb/KB-07.md`](kb/KB-07.md)
- [`kb/KB-08.md`](kb/KB-08.md)
- [`kb/KB-09.md`](kb/KB-09.md)
- [`kb/KB-10.md`](kb/KB-10.md)
- [`lab_mimic.py`](lab_mimic.py)
- [`model.py`](model.py)
- [`rag.py`](rag.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Ask three questions with no retrieval, and mark each answer right or wrong against the articles: 
```
python check_direct.py "How do I reset my password?"
```
3. Chunk the articles at their headings, and build the index. Every chunk keeps its article id and section. 
```
python index.py
```
4. Answer the same questions from retrieved chunks only, with a citation, and check every citation was actually retrieved. Then ask a question no article covers: the model isn't asked, and the gap goes to `gaps.log`. 
```
python rag.py "How do I reset my password?"
python rag.py "How do I book a meeting room?"
```
5. Change an article, show the stale-index warning, rebuild, and show the new answer.
6. Record each question's answer, its citation, and whether the citation check passed: the three from the lesson, two of your own, the uncovered one, and the one asked after the change.

## You're done when

- [ ] Every answer cites an article that was actually retrieved, or is flagged.
- [ ] A question nothing covers is logged as a gap, without asking the model.
- [ ] A changed article triggers the stale warning, and the rebuilt index gives the new answer.

## If it doesn't work

- **The answer is confident but has no source.** That's the no-retrieval answer: the model invented it. Answer only from retrieved chunks.
- **An answer is out of date after you edited an article.** The index was built before the change. Rebuild it whenever articles change.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v3](../p7v3/) · [All lessons](../README.md) · [p7v5 →](../p7v5/)
