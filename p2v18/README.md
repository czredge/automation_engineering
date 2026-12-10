# P2-V18 · Evaluating AI Results

Stage 2 · Automation and AI · lesson 30 of 88

*"It seems to work" isn't a test. Measure whether an AI tool is actually right by comparing it with known answers, and learn why a perfect score can mean nothing.*

**Book:** *Automation Engineering*, chapter P2-V18. The chapter explains the lesson and links to its video.

## Goal

Evaluate an AI system on accuracy, consistency, usefulness, latency and cost; build a labeled test set; read recall and a confusion matrix; avoid overfitting with a held-out set; and decide with all five measures.

## Before you start

- **Builds on:** P2-V9 (the classifier), P2-V14 (AI APIs), P2-V17 (security cases).
- **Time:** about 3 hours.
- **Needs:** includes `eval_harness.py`, `golden.tsv`, `holdout.tsv` and `rubric.md`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `eval_harness.py`
- `golden.tsv`
- `holdout.tsv`
- `RESULTS.md`
- `classify_logs_api.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Compare outputs against known answers.**

Run `eval_harness.py` for the `rules` and `ml` systems, on `golden.tsv` and on `holdout.tsv`, and compare. With a key and approval, run the `llm` system with five repeats, and add its row to the results table.

Score ten answers with the rubric. Write one paragraph: which system would you use for triage, and why? Back it with numbers.

## Lab walkthrough

Every metric for the `rules` and `ml` systems in the video is real output of `eval_harness.py` (Ubuntu 24.04, Python 3.13, scikit-learn 1.9.1); `RESULTS.md` has the full tables. The language-model consistency grid and the "seconds per batch" latency are illustrative: no language model was evaluated in production, so the `llm` row is yours to fill in. The `llm` system uses `classify_logs_api.py` from P2-V14.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
