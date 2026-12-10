# Lab: cost, speed and reliability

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
