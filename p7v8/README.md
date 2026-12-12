# P7-V8 · Evaluating AI Workflows

Stage 7 · AI Integration · Lesson 71 of 88

*Three tickets looked right, so the prompt must be fine? Build a 30-ticket test set labeled by a person, score category, priority and the article each draft cites, then change the prompt and see exactly what it fixed. Then make a change that raises the score and still breaks two good answers.*

**Video:** this lesson's video is linked from chapter P7-V8 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Build a 30-ticket test set, and measure classification and draft quality before and after a prompt change.

## Before you start

**Builds on:** P2-V18 (evaluation), P7-V1 to P7-V4 (the workflow being measured)

**Before you start:** Lab folder `p7v8`. Time: about 3–4 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`classify.py`](classify.py)
- [`compare.py`](compare.py)
- [`eval.py`](eval.py)
- [`index.json`](index.json)
- [`lab_mimic.py`](lab_mimic.py)
- [`misses.py`](misses.py)
- [`model.py`](model.py)
- [`prompt_v1.txt`](prompt_v1.txt)
- [`prompt_v2.txt`](prompt_v2.txt)
- [`report.py`](report.py)
- [`schema.json`](schema.json)
- [`testset.jsonl`](testset.jsonl)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Label at least 30 real-looking tickets with the expected category, priority, and the article a good draft should cite (or none), or start from the folder's set. Remove names and personal details from anything real.
3. Run a baseline, and read every miss. For each, decide whether it's the workflow's fault or the label's, and write down why. 
```
python eval.py v1 prompt_v1.txt
python misses.py v1
```
4. Make one change aimed at the biggest group of misses, and compare ticket by ticket: 
```
python eval.py v2 prompt_v2.txt
python compare.py v1 v2
```
5. Make one more change, and decide in writing whether what it fixed is worth what it broke: 
```
MIN_SCORE=5 python eval.py v3 prompt_v2.txt
python compare.py v2 v3
python report.py v1 v2 v3
```
6. Run the same set twice, and decide how big a difference you'd trust. With a real model, use temperature 0, and expect some variation.

## You're done when

- [ ] Every miss in the baseline is explained: the workflow's fault, or the label's.
- [ ] `eval_report.md` shows the table, and the fixed and broke lists for each change.
- [ ] You've written what you changed, what it cost, and whether you'd ship it.

## If it doesn't work

- **The total went up, so the change looks good.** Compare ticket by ticket: a total can go up while something important breaks.
- **Two runs give different results.** Real models vary on the same input; lab-mimic doesn't. Run the set more than once before trusting a small difference.

## About this kit

Measure the ticket workflow on a labelled test set, change one thing, and see exactly what it fixed and what it broke.

```bash
python lab_mimic.py &                        # the lab's scripted stand-in model on :8800 (skip if you use a real one)
python eval.py v1 prompt_v1.txt              # score: category, priority, and whether the draft cites the right article
python misses.py v1                          # every miss, with the ticket text
python eval.py v2 prompt_v2.txt              # one change: "VPN problems are network, even when they mention a password."
python compare.py v1 v2                      # FIXED / BROKE, ticket by ticket
MIN_SCORE=5 python eval.py v3 prompt_v2.txt  # a second change: only draft when the article matches well
python compare.py v2 v3                      # fixed four, broke two
python report.py v1 v2 v3                    # eval_report.md
```

**The test set** (`testset.jsonl`): 30 tickets, each labelled by a person with the expected category, priority, and the article a good draft should cite (`null` means no article fits, so it should go to a person). The labels are the expensive, valuable part. Some misses are the label's fault: decide, fix the label or the workflow, and write down why.

**Rules of thumb**
- Change one thing at a time, and compare ticket by ticket, not just the totals: a total can go up while something important breaks.
- Not all misses cost the same. A draft that goes to a person costs a minute; a wrong article sent to a user costs trust.
- Don't tune numbers to these 30 tickets until they're perfect. Keep some tickets aside that you only use for the final check.
- Real models can give different answers on the same input. Run the set more than once (and use temperature 0) before trusting a small difference. The lab's stand-in is deterministic.
- Run the evaluation before every prompt change and every model change, and keep the report.

**The model is lab-mimic**, the lab's small scripted stand-in (`lab_mimic.py`), so the numbers here are its numbers. Comparing models is what an evaluation is for: point it at a real one and run the same 30 tickets.
- Ollama (ollama.com): `MODEL_URL=http://localhost:11434/v1  MODEL=<a small instruct model you pulled>`
- llama.cpp's `llama-server` with a GGUF model from huggingface.co: `MODEL_URL=http://localhost:8080/v1`
- LM Studio (lmstudio.ai): `MODEL_URL=http://localhost:1234/v1`

Only `MODEL_URL` and `MODEL` change. Check each model's licence before using it at work.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v7](../p7v7/) · [All lessons](../README.md) · [p7v9 →](../p7v9/)
