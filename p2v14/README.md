# P2-V14 · AI APIs

Stage 2 · Automation and AI · lesson 26 of 88

*Thousands of log lines and no time to read them. Use Python and an AI API to classify them automatically, and handle the parts the chat window hid: the key, the format, the errors and the bill.*

**Book:** *Automation Engineering*, chapter P2-V14. The chapter explains the lesson and links to its video.

## Goal

Send a request to an AI API from Python, protect the API key, get structured JSON output and validate it, handle errors and retries, estimate cost, and treat both the input and the output as untrusted.

## Before you start

- **Builds on:** P2-V2 (Python and APIs), P2-V11 (prompt structure).
- **Time:** about 2–3 hours.
- **Needs:** includes `classify_logs_api.py` and `sample_logs.txt`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `classify_logs_api.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Use Python to classify synthetic log messages.**

Run `classify_logs_api.py` with `--dry-run`, and read the request it would send. Run it with `--mock`, then force a 429 and a 529, and confirm the exit code is not zero.

If you have an API key and approval, run it for real on the synthetic file, and record the tokens and the estimated cost. Then compare the labels with your own, and write down any you disagree with, and why.

## Lab walkthrough

No real model output appears in the video, because the production environment had no API key; the 401 shown is a real response to a deliberately fake key. The model name defaults to the one set in the script and can be changed with the `CLAUDE_MODEL` environment variable. The price constants `PRICE_IN_PER_MTOK` and `PRICE_OUT_PER_MTOK` are examples; set them from the official pricing page before trusting the estimate. The sample data uses documentation IP ranges, private ranges and lab host names.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
