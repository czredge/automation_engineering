# P7-V4 · Retrieval for Business Knowledge

**Stage 7: AI Integration** · Lesson 67 of 88

> Ask a model how to reset a password, and it confidently gives an address that doesn't exist. Make it answer from the company's own IT articles instead: chunk them, retrieve the best pieces, require a citation and check it, refuse when nothing matches, and catch the answer that went out of date the moment an article changed.

## Goal

See a model invent business facts, chunk a knowledge base with sources on every piece, retrieve and answer only from retrieved pieces, check citations, answer "I don't know" without asking the model, log gaps, and detect a stale index.

## Before you start

- **Builds on:** P2-V15 (RAG), P7-V1 (validating output)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Let the assistant answer from the lab's fictional IT knowledge base, citing the article it used.**

First ask without retrieval, and mark which answers are right. Then chunk and index the articles, keeping the source on every piece. Answer from retrieved pieces only, with a citation you check. Then handle the edges: a question nothing covers, and an article that changes.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `ask_direct.py`, `check_direct.py`, `index.py`, `kb/`, `lab_mimic.py`, `model.py`, `rag.py`, `README.md`, `WORKSHEET.md`.

## Lab walkthrough

`lab-mimic` picks sentences from the articles it is given and cites them, and answers from "memory" when given none. For a real model, use Ollama, llama.cpp's server or LM Studio. A good test list has the three questions from the lesson, two of your own, one question no article covers, and one asked again after you change an article. Record, for each, the answer, its citation, and whether the citation check passed.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P7-V3](../p7v3/) · [All lessons](../README.md) · [P7-V5 →](../p7v5/)
