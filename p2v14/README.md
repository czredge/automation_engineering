# P2-V14 · AI APIs

**Stage 2: Automation and AI** · Lesson 26 of 88

> Thousands of log lines and no time to read them. Use Python and an AI API to classify them automatically, and handle the parts the chat window hid: the key, the format, the errors and the bill.

## Goal

Send a request to an AI API from Python, protect the API key, get structured JSON output and validate it, handle errors and retries, estimate cost, and treat both the input and the output as untrusted.

## Before you start

- **Builds on:** P2-V2 (Python and APIs), P2-V11 (prompt structure)
- **Time:** about 2–3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Use Python to classify synthetic log messages.**

Run `classify_logs_api.py` with `--dry-run`, and read the request it would send. Run it with `--mock`, then force a 429 and a 529, and confirm the exit code is not zero.

If you have an API key and approval, run it for real on the synthetic file, and record the tokens and the estimated cost. Then compare the labels with your own, and write down any you disagree with, and why.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `classify_logs_api.py`, `README.md`, `sample_logs.txt`.

## Lab walkthrough

No real model output appears in the video, because the production environment had no API key; the 401 shown is a real response to a deliberately fake key. The model name defaults to the one set in the script and can be changed with the `CLAUDE_MODEL` environment variable. The price constants `PRICE_IN_PER_MTOK` and `PRICE_OUT_PER_MTOK` are examples; set them from the official pricing page before trusting the estimate. The sample data uses documentation IP ranges, private ranges and lab host names.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V13](../p2v13/) · [All lessons](../README.md) · [P2-V15 →](../p2v15/)
