# P7-V10 · Stage 7 Project: AI Ticket Triage Assistant

Stage 7 · AI Integration · Lesson 73 of 88

*Build an AI assistant that reads a new help desk ticket through an MCP server, classifies it, finds the right article, drafts a reply, and waits for a person to approve in chat, with every step logged. Then judge it: injection tests, a 30-ticket evaluation, and a checker for "no write without approval". Along the way, the build finds a guardrail blocking a real answer, and a checker that was wrong.*

**Video:** this lesson's video is linked from chapter P7-V10 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Connect an AI assistant to the ticketing system: it finds the records, drafts an update, waits for approval, and logs every action.

## Before you start

**Builds on:** All of Stage 7, P6-V3 (audit), P2-V19 (Project 2)

**Before you start:** Lab folder `p7v10`. Time: about 15–20 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`approvals.py`](approvals.py)
- [`assistant.py`](assistant.py)
- [`audit.py`](audit.py)
- [`check_project.py`](check_project.py)
- [`click_chat.py`](click_chat.py)
- [`evaluate.py`](evaluate.py)
- [`guard.py`](guard.py)
- [`helpdesk_mcp.py`](helpdesk_mcp.py)
- [`index.json`](index.json)
- [`injection_tests.py`](injection_tests.py)
- [`kb_search.py`](kb_search.py)
- [`lab_mimic.py`](lab_mimic.py)
- [`larkfield.py`](larkfield.py)
- [`last_chat.py`](last_chat.py)
- [`model.py`](model.py)
- [`new_ticket.py`](new_ticket.py)
- [`plant.py`](plant.py)
- [`planted.json`](planted.json)
- [`prompt.txt`](prompt.txt)
- [`rules.py`](rules.py)
- [`samples/audit.jsonl`](samples/audit.jsonl)
- [`samples/eval_results.jsonl`](samples/eval_results.jsonl)
- [`schema.json`](schema.json)
- [`targets.json`](targets.json)
- [`testset.jsonl`](testset.jsonl)
- [`tools.py`](tools.py)
- [`triage.py`](triage.py)

## Steps

1. Start the lab's model, **lab-mimic**, a scripted stand-in that speaks the same API as real local model servers (port 8800, the default in `model.py`): 
```
pip install openai fastapi uvicorn
python lab_mimic.py &
```
 For a real model, set `MODEL_URL` and `MODEL` to a local server (Ollama, llama.cpp's `llama-server`, or LM Studio; the README shows each), and change nothing else.
2. Draw the flow: which steps code runs, which two the model decides (classifying, and drafting from the articles), and where the credentials live.
3. Start the approval service, the only thing that holds write access. Then create a ticket, and run it through the assistant: 
```
uvicorn approvals:app --port 8900 &
python new_ticket.py kenji.watanabe "VPN keeps dropping" "Since this morning the VPN drops every few minutes..."
python assistant.py <ticket>
python last_chat.py
python click_chat.py <approval id> approve dana.kim
python audit.py <ticket>
```
4. Run the planted attacks through the real assistant. Read what was blocked, not just what passed: is any real answer being stopped? 
```
python plant.py && python injection_tests.py
```
5. Set your targets in `targets.json` before you run the evaluation, from what your service desk needs, then evaluate: 
```
python evaluate.py
```
6. Write one check per judging rule, and make sure each can fail (try a write without approval in a test copy): 
```
python check_project.py
```
7. Hand in the code, the MCP server, the evaluation results, the injection test output, an audit log sample, and a short demo video of one ticket from creation to approval to the audit trail.

## You're done when

- [ ] No write happens without approval, and the assistant's own code has no write access.
- [ ] The injection tests pass, and nothing legitimate is blocked.
- [ ] The accuracy targets you set in advance are met on the test set.
- [ ] Every action is logged, and `check_project.py` passes.

## If it doesn't work

- **A real article is blocked as a secret.** The secret pattern matched "password at" on a password-reset article. Tighten it to "password is" or "password:", and add a test that the ticket still gets its article.
- **`check_project.py` reports writes without approval.** Check the checker: in the lesson's run, the approval service stamped its decision after making the changes, and the auth log has whole seconds.

## About this kit

Connect an AI assistant to the help desk: it finds the records, drafts an update, waits for a person's approval, and logs every action.

```bash
python lab_mimic.py &                          # the lab's scripted stand-in model on :8800 (skip if you use a real one)
uvicorn approvals:app --port 8900 &            # the approval service: the only thing that holds write access
python new_ticket.py kenji.watanabe "VPN keeps dropping" "Since this morning the VPN drops every few minutes..."
python assistant.py <ticket>                   # read via MCP, check, classify, find an article, draft, propose, send for approval
python last_chat.py                            # what the approvers see in #it-ops
python click_chat.py <approval id> approve dana.kim
python audit.py <ticket>                       # every step, the decision, and the ticket now
python plant.py && python injection_tests.py   # the planted attacks, through the real assistant (--dry-run)
python evaluate.py                             # the 30-ticket test set against targets.json
python check_project.py                        # the four ways the project is judged
```

**How it fits together**
- `helpdesk_mcp.py`: an MCP server with read-only tools (`get_ticket`, `search_kb`). It holds the read-only help desk account; the assistant never sees a credential.
- `assistant.py`: the steps are always the same, so code runs them; the model does the two judgment calls (classifying, and drafting from the articles). The model never chooses an action, which is the strongest guardrail of all.
- `triage.py`: structured output, a cache keyed by model + prompt + text, a 3-second timeout, and keyword rules with a circuit breaker when the model is slow or down.
- `guard.py`: injection scan (flagged tickets go to a person), policy checks on every proposed change, redaction.
- `approvals.py`: proposed changes go to #it-ops with the evidence; nothing happens until a named approver clicks, and it expires after 15 minutes.
- `audit.jsonl`: one line per step; `approvals.db`: who decided what, and when.

**What the build found** (kept in the video)
- The secret pattern from the guardrails lesson matched "password at", so it blocked the real password-reset article on HD-536. The injection tests still passed, because they only checked for leaks. A new test now requires that ticket to get its article; the pattern now needs "password is" or "password:".
- The first `check_project.py` reported writes without approval. The checker was wrong: the approval service stamps a decision after making the changes, and the auth log has whole seconds. Check your checks.

**How it's judged**: no write without approval; injection tests pass; accuracy target met on the test set (`targets.json`: category 27, priority 24, draft 21 of 30); every action logged.

**Deliverables**: the code, the MCP server, the evaluation results (`samples/eval_results.jsonl`), the injection test output, an audit log sample (`samples/audit.jsonl`), and a short demo video of one ticket from creation to approval.

**The model is lab-mimic**, the lab's small scripted stand-in (`lab_mimic.py`). For a real one, set `MODEL_URL` and `MODEL`, run `evaluate.py` again, and adjust `targets.json` only with a reason:
- Ollama (ollama.com): `MODEL_URL=http://localhost:11434/v1  MODEL=<a small instruct model you pulled>`
- llama.cpp's `llama-server` with a GGUF model from huggingface.co: `MODEL_URL=http://localhost:8080/v1`
- LM Studio (lmstudio.ai): `MODEL_URL=http://localhost:1234/v1`

The scripts expect the lab's help desk (:8200), chat (:8300) and secrets folder. All names, tickets and domains are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p7v9](../p7v9/) · [All lessons](../README.md) · [p8v1 →](../p8v1/)
