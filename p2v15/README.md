# P2-V15 · Connecting AI to Information

**Stage 2: Automation and AI** · Lesson 27 of 88

> A general AI model doesn't know your systems. Make it answer from your own documents instead, with citations: the basics of retrieval-augmented generation (RAG).

## Goal

Index documents as chunks and embeddings, compare keyword, semantic and hybrid search, measure retrieval on questions with known answers, build a grounded prompt, and handle questions the documents can't answer.

## Before you start

- **Builds on:** P2-V10 (context window), P2-V14 (AI APIs)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Answer questions using a small collection of lab documents.**

Write five or six short documents about your own lab, or start with the lesson's, and index them. Write eight questions with known answers, including two that the documents can't answer.

Run `eval`, compare keyword, semantic and hybrid search, and look at every miss. Then look at the prompts with `--dry-run`. If you have a key, ask for real, and check every citation.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `docs/`, `questions.txt`, `rag_lab.py`, `README.md`.

## Lab walkthrough

Every score, search result, eval line and dry-run prompt in the video is real output of `rag_lab.py` (Ubuntu 24.04, Python 3.13, spaCy 3.8.18 with the `en_core_web_lg` 3.8.0 word vectors, and scikit-learn). The production environment couldn't download models from Hugging Face, so it used spaCy's offline word vectors instead of a modern embedding model.

The lesson's first attempt used `en_core_web_md`, whose vectors are pruned to 20,000 rows, so "backups" and "backup" scored only 0.20; switching to `en_core_web_lg` fixed it. Averaging every token, including words such as "the", also made every chunk look alike, so the script averages content words only.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V14](../p2v14/) · [All lessons](../README.md) · [P2-V16 →](../p2v16/)
