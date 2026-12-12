# P7-V6 · Human-in-the-Loop Approvals

Stage 7 · AI Integration · Lesson 69 of 88

*Let an AI assistant resolve tickets by itself, and it confidently closes a laptop request with an article about slow laptops. Take its write access away: it proposes changes, a person sees the evidence in chat and approves or rejects, and an unanswered request expires with nothing changed.*

**Video:** this lesson's video is linked from chapter P7-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Make every write action wait for a person to approve it in the chat channel.

## Before you start

**Builds on:** P7-V5 (the drafting agent), P5-V2 (approvals and waits), P5-V8 (deciding versus doing)

**Before you start:** Lab folder `p7v6`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`approvals.py`](approvals.py)
- [`click_chat.py`](click_chat.py)
- [`kb_search.py`](kb_search.py)
- [`lab_mimic.py`](lab_mimic.py)
- [`larkfield.py`](larkfield.py)
- [`model.py`](model.py)
- [`resolver.py`](resolver.py)
- [`resolver_v1.py`](resolver_v1.py)
- [`tools.py`](tools.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. See why the assistant shouldn't write directly: run the version that can, and check the ticket afterwards. 
```
python resolver_v1.py 528
```
3. Start the gate, which holds the only account that can write. Use two minutes while testing; in use it's 15. 
```
APPROVAL_MINUTES=2 uvicorn approvals:app --port 8900 &
```
4. Run the assistant with no write credentials at all. Its writes are proposed as one change set, posted to `#it-ops` with the ticket, every change in full, and the article it's based on: 
```
python resolver.py 528
```
5. Run three: one you reject, one you approve, and one you ignore until it expires. A person decides from the message's links, signed per approver: 
```
python click_chat.py <id> reject ana.ruiz
```
6. Try a second click on a decided change set, and a forged link. For each of the three outcomes, keep the chat message, the ticket before and after, and its row in `approvals.db`.

## You're done when

- [ ] The assistant has no write credentials; only the approval service can write.
- [ ] Approve acts once, reject and expiry do nothing, and chat is told.
- [ ] A second click gets 409, a forged link gets 403, and every decision is in `approvals.db`.

## If it doesn't work

- **A change set expires before you can click.** The test limit is two minutes. Raise `APPROVAL_MINUTES`, or click sooner.
- **The approver's link is refused with 403.** Links are signed for each approver. Use the link for the person who's clicking.

## About this kit

Every write action the assistant proposes waits for a person to approve it in the chat channel.

```bash
python resolver_v1.py 528                                   # the assistant may write: it comments and resolves, by itself, with the wrong article
APPROVAL_MINUTES=2 uvicorn approvals:app --port 8900 &      # the gate: holds the only account that can write
python resolver.py 528                                      # reads run; writes are only proposed, as one change set
python click_chat.py <id> reject ana.ruiz                   # a person decides, from the message in #it-ops
```

**Draft vs act:** the assistant (`resolver.py`) has no write credentials at all. Only the approval service can write, and only after a person approves.

**Showing evidence:** the chat message shows the ticket, every proposed change in full, and the article it's based on, so the approver can judge it without opening anything.

**The gate:** one change set per run (all or nothing); links signed per approver (a forged link gets 403); a second click gets 409; no answer within the time limit means nothing happens (`expired`), and chat is told. Every decision is in `approvals.db`.

The model is **lab-mimic**, the lab's scripted stand-in (`lab_mimic.py`). For a real one: Ollama (ollama.com), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai), with a model that supports tool calling.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v5](../p7v5/) · [All lessons](../README.md) · [p7v7 →](../p7v7/)
