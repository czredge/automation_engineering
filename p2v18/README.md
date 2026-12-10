# P2-V18 · Evaluating AI Results

**Stage 2: Automation and AI** · Lesson 30 of 88

> "It seems to work" isn't a test. Measure whether an AI tool is actually right by comparing it with known answers, and learn why a perfect score can mean nothing.

## Goal

Evaluate an AI system on accuracy, consistency, usefulness, latency and cost; build a labeled test set; read recall and a confusion matrix; avoid overfitting with a held-out set; and decide with all five measures.

## Before you start

- **Builds on:** P2-V9 (the classifier), P2-V14 (AI APIs), P2-V17 (security cases)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Compare outputs against known answers.**

Run `eval_harness.py` for the `rules` and `ml` systems, on `golden.tsv` and on `holdout.tsv`, and compare. With a key and approval, run the `llm` system with five repeats, and add its row to the results table.

Score ten answers with the rubric. Write one paragraph: which system would you use for triage, and why? Back it with numbers.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with the files below.

In `lab/`: `classify_logs_api.py`, `eval_harness.py`, `golden.tsv`, `holdout.tsv`, `RESULTS.md`, `rubric.md`.

## Lab walkthrough

Every metric for the `rules` and `ml` systems in the video is real output of `eval_harness.py` (Ubuntu 24.04, Python 3.13, scikit-learn 1.9.1); `RESULTS.md` has the full tables. The language-model consistency grid and the "seconds per batch" latency are illustrative: no language model was evaluated in production, so the `llm` row is yours to fill in. The `llm` system uses `classify_logs_api.py` from P2-V14.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V17](../p2v17/) · [All lessons](../README.md) · [P2-V19 →](../p2v19/)
