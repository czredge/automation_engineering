# Lab: evaluating an AI workflow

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
