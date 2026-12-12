# P7-V9 · Cost, Speed and Reliability

Stage 7 · AI Integration · Lesson 72 of 88

*Count the calls and tokens your AI step really uses, cache answers without serving stale ones, find out why a 2-second timeout took 7.5 seconds, and add a rules fallback and a circuit breaker, so tickets still route when the model is slow or down.*

**Video:** this lesson's video is linked from chapter P7-V9 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Add a fallback so tickets still route by rules when the model is slow or down.

## Before you start

**Builds on:** P7-V1 (structured output), P7-V8 (the test set), P4-V4 (timeouts and retries)

**Before you start:** Lab folder `p7v9`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`cached_v1.py`](cached_v1.py)
- [`fault.py`](fault.py)
- [`lab_mimic.py`](lab_mimic.py)
- [`model.py`](model.py)
- [`one.py`](one.py)
- [`prompt_v1.txt`](prompt_v1.txt)
- [`prompt_v2.txt`](prompt_v2.txt)
- [`rules.py`](rules.py)
- [`schema.json`](schema.json)
- [`testset.jsonl`](testset.jsonl)
- [`triage.py`](triage.py)
- [`usage.py`](usage.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Measure calls, tokens, and time on the 30 test tickets, with and without structured output. Work out what 1,000 tickets would cost at your provider's price, or how long they'd take locally. 
```
python usage.py prompt_v2.txt
python usage.py prompt_v2.txt --structured
PRICE_IN=1 PRICE_OUT=4 python usage.py prompt_v2.txt --structured   # example prices only
```
3. Try a cache keyed on the ticket text only, then change the prompt, and see it serve old answers: 
```
python cached_v1.py prompt_v1.txt
python cached_v1.py prompt_v2.txt
```
4. Make the model slow, and time one call with a timeout, with and without the client's own retries: 
```
python fault.py slow 5000 && python one.py
MODEL_TIMEOUT=2 python one.py
MODEL_TIMEOUT=2 MODEL_RETRIES=0 python one.py
```
5. Run triage slow, then down, then back, and score it: 
```
python triage.py prompt_v2.txt --score
python fault.py down && python triage.py prompt_v2.txt
python fault.py ok && python triage.py prompt_v2.txt --score
```
6. Score the fallback, and say how people will know which tickets it handled: every route is in `triage.log`.

## You're done when

- [ ] You have calls, tokens, and time for the test set, and a cost or time for 1,000 tickets.
- [ ] The cache key includes the model and the prompt, and a prompt change doesn't serve old answers.
- [ ] Tickets kept routing when the model was slow and down, and you've scored the fallback.

## If it doesn't work

- **A 2-second timeout takes 7.5 seconds.** The OpenAI Python client retries twice by default. Set its retries to 0, and do your own retrying on purpose.
- **`fault.py` does nothing.** It only works with the stand-in. With a real server, stop it to test "down".

## About this kit

Measure what the AI step costs, stop paying twice, stop waiting forever, and keep tickets moving when the model is slow or down.

```bash
python lab_mimic.py &                                   # the lab's scripted stand-in model on :8800 (skip if you use a real one)
python usage.py prompt_v2.txt                           # calls, tokens and time for the 30 test tickets (retries add calls)
python usage.py prompt_v2.txt --structured              # structured output: no retries, fewer tokens
PRICE_IN=1 PRICE_OUT=4 python usage.py prompt_v2.txt --structured   # example prices per million tokens: use your provider's
python cached_v1.py prompt_v1.txt                       # a cache keyed on the ticket text only...
python cached_v1.py prompt_v2.txt                       # ...still returns the old answers after a prompt change
python fault.py slow 5000 && python one.py              # the stand-in now takes 5 s
MODEL_TIMEOUT=2 python one.py                           # 7.5 s, not 2: the client retries twice by default
MODEL_TIMEOUT=2 MODEL_RETRIES=0 python one.py           # 2 s
python triage.py prompt_v2.txt --score                  # slow: three timeouts, then the breaker routes everything by rules
python fault.py down && python triage.py prompt_v2.txt  # down: the same, in milliseconds
python fault.py ok && python triage.py prompt_v2.txt --score   # back: model again, then cache
```

**What `triage.py` does**
- **Cache** answers by model + prompt + ticket text. Leave the prompt or model out of the key, and a prompt change keeps serving old answers.
- **Timeout** of 3 seconds per attempt, and **no hidden retries** (the OpenAI client retries twice by default, so a 2-second timeout took 7.5 seconds).
- **Fallback** to plain keyword rules (`rules.py`) when the model fails. Rules got 15 of 30 categories right against the model's 29, so every ticket's route is logged in `triage.log`: re-check rule-routed tickets when the model is back.
- **Circuit breaker**: after three failures in a row, skip the model for 60 seconds instead of waiting on every ticket.

**Token costs**: the instructions are sent with every ticket, so input tokens are most of the bill. Keep the fixed part of the prompt first and identical across calls: many model servers and providers can reuse it (prompt caching). With a local model there's no bill per token; the cost is the hardware and the time.

**The model is lab-mimic**, the lab's small scripted stand-in (`lab_mimic.py`), which answers instantly unless you slow it down with `fault.py`. A real model is slower; measure it the same way.
- Ollama (ollama.com): `MODEL_URL=http://localhost:11434/v1  MODEL=<a small instruct model you pulled>`
- llama.cpp's `llama-server` with a GGUF model from huggingface.co: `MODEL_URL=http://localhost:8080/v1`
- LM Studio (lmstudio.ai): `MODEL_URL=http://localhost:1234/v1`

`fault.py` only works with the stand-in. With a real server, stop it to test "down".

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v8](../p7v8/) · [All lessons](../README.md) · [p7v10 →](../p7v10/)
