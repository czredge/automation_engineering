# Capstone · Capstone: Deliver an AI-Powered Automation

Professional Capstone · Lesson 81 of 88

*A sponsor asks for an AI agent with admin rights so access requests are instant. Security says never. Find where the 3.5 days really go, then build an assistant that reads the request, checks the directory through an MCP server, and asks the group's owner to approve in chat before a narrowly scoped account makes the change. Evaluate it, attack it, break it on purpose, hand it over, and measure the pilot honestly.*

**Video:** this lesson's video is linked from chapter Capstone of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

From a fictional company brief, discover the problem, then design, build, and deliver an automation that integrates two systems through APIs and an MCP server, uses an AI assistant under human approval, and runs with monitoring and an audit trail.

## Before you start

**Builds on:** The whole course, especially P5-V8, P6-V7, P7-V10 and P8-V7

**Before you start:** Lab folder `capstone`. Time: about 40–60 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`access_assistant.py`](access_assistant.py)
- [`access_pilot.csv`](access_pilot.csv)
- [`access_requests.csv`](access_requests.csv)
- [`approvals.py`](approvals.py)
- [`architecture.mmd`](architecture.mmd)
- [`brief.md`](brief.md)
- [`catalog.json`](catalog.json)
- [`check_capstone.py`](check_capstone.py)
- [`click_chat.py`](click_chat.py)
- [`decisions.md`](decisions.md)
- [`dir_log.py`](dir_log.py)
- [`evaluate.py`](evaluate.py)
- [`guard.py`](guard.py)
- [`handover/README.md`](handover/README.md)
- [`handover/handover_test.md`](handover/handover_test.md)
- [`handover/runbook.md`](handover/runbook.md)
- [`handover/support.md`](handover/support.md)
- [`index.json`](index.json)
- [`kb_search.py`](kb_search.py)
- [`lab_mimic.py`](lab_mimic.py)
- [`larkfield.py`](larkfield.py)
- [`larkfield_mcp.py`](larkfield_mcp.py)
- [`last_chat.py`](last_chat.py)
- [`mermaid.json`](mermaid.json)
- [`model.py`](model.py)
- [`monitor_rule.txt`](monitor_rule.txt)
- [`new_request.py`](new_request.py)
- [`notes.md`](notes.md)
- [`plant.py`](plant.py)
- [`prompt.txt`](prompt.txt)
- [`prompt_v2.txt`](prompt_v2.txt)
- [`request_times.py`](request_times.py)
- [`roles/dana-kim-security.md`](roles/dana-kim-security.md)
- [`roles/hannah-lind-sponsor.md`](roles/hannah-lind-sponsor.md)
- [`roles/ines-moreau-requester.md`](roles/ines-moreau-requester.md)
- [`roles/lee-park-it-desk-side.md`](roles/lee-park-it-desk-side.md)
- [`samples/audit.jsonl`](samples/audit.jsonl)
- [`scope.md`](scope.md)
- [`security_tests.py`](security_tests.py)
- [`status.py`](status.py)
- [`testset.jsonl`](testset.jsonl)
- [`tools.py`](tools.py)
- [`value.py`](value.py)
- [`value_report.md`](value_report.md)

## Steps

1. Discover: interview the four roles, measure where the time goes, and write the real problem in one sentence: 
```
python request_times.py access_requests.csv
```
2. Scope: one page, with three measures, baselines, and targets, including one for safety. Then a decision record with at least three options, the one you rejected and why, and the consequences.
3. Build: a read-only MCP server; the model for one narrow job with structured output; code for every check; approval by the people who own the decision; and a narrowly scoped account for the change. Create the directory accounts with `dir-accounts` (`svc-access-read` with `users:read`, and `svc-access` with `groups:add` for four groups), and start lab-mimic (`python lab_mimic.py &`) or point `MODEL_URL` and `MODEL` at a real model.
4. Run one request end to end: 
```
python new_request.py lotte.vandijk "CRM exports for the campaign" "I need the sales CRM exports..."
python access_assistant.py <ticket>
python last_chat.py; python click_chat.py <approval> approve hannah.lind
python status.py <ticket>; python dir_log.py lotte.vandijk 1
```
5. Test it: an evaluation with targets, security tests that try to make it do what it mustn't, and failures on purpose (the model, and the directory) that the monitor detects: 
```
python evaluate.py prompt.txt
python plant.py && python security_tests.py
```
6. Hand it over: a README, runbook, and support model, and a handover test with someone who didn't build it.
7. Prove value, then check every judging rule from evidence: 
```
python value.py
python check_capstone.py
```
8. Record a ten-minute walkthrough video, in the order of this chapter: the problem with its number, the decision record, one request end to end, the evaluation, the attacks, the failures, the handover findings, the value report, and the five rules. Show evidence rather than code.

## You're done when

- [ ] It solves the stated problem end to end.
- [ ] No AI action happens without approval by the decision's owner.
- [ ] Failures are detected: the model and the directory outages raised alerts.
- [ ] Value is measured honestly, and the trade-offs are explained in the decision record.
- [ ] `check_capstone.py` passes, and you've handed in every deliverable and the video.

## If it doesn't work

- **The evaluation is below target.** Read the misses. In the lesson's run, the first prompt picked a team the requester only mentioned (17 of 20); one change to the prompt fixed it.
- **A model failure never shows up in the monitor.** The client's retries absorbed it. Check what your client retries, and make failed runs visible.
- **Tickets sent "to a person" go nowhere.** Post them where someone watches, such as `#it-ops`, and test it in the handover.

## About this kit

From a fictional company brief ("give an AI agent admin rights so access is instant") to a delivered access assistant: discovery, scope, decision record, the build, evaluation and security tests, monitoring, a handover pack and a value report.

```bash
python request_times.py access_requests.csv            # discovery: where the 3.5 days go
python new_request.py lotte.vandijk "CRM exports for the campaign" "I need the sales CRM exports..."
python access_assistant.py <ticket>                    # read via MCP, extract with the model, check the directory, ask the group owner
python last_chat.py; python click_chat.py <approval> approve hannah.lind
python status.py <ticket>; python dir_log.py lotte.vandijk 1    # the ticket, the groups, the assistant's audit, the directory's own log
python evaluate.py prompt.txt                          # 20 labelled requests: target 18 right and 0 unsafe
python plant.py && python security_tests.py            # injection, hidden instruction, privileged group, someone else, a secret
python value.py                                        # baseline vs pilot, and changes without approval from the real logs
python check_capstone.py                               # the five ways the capstone is judged
```

**How it fits together** (`architecture.mmd`, `decisions.md`)
- Two systems through their APIs: the help desk and the directory. A read-only MCP server (`larkfield_mcp.py`) gives the assistant tickets, users and the group catalog.
- The model does one thing: free text to {user, group, reason}, with structured output. Code does the checks.
- The assistant has no write access. The approval service (`approvals.py`, `tools.py`) asks the group's owner in chat, and only then adds the person with an account limited to four groups, and resolves the ticket. The directory's own log records who asked, who approved, and why.
- Monitoring: a heartbeat to the monitor (`monitor_rule.txt`); failed runs and silence alert in #it-ops. Tickets it won't handle are posted to #it-ops.

**Found along the way** (kept in the video): the first prompt picked a team the requester only mentioned (17 of 20, below target); a model failure was absorbed by the client's retries; tickets sent "to a person" went nowhere until the handover test caught it.

**Lab setup:** the directory accounts `svc-access-read` (users:read) and `svc-access` (groups:add for sales, finance, warehouse, vpn-users) are created with `dir-accounts`; the model is the lab's scripted stand-in (`lab_mimic.py`). For a real model: Ollama (ollama.com), llama.cpp's `llama-server` with a GGUF model from huggingface.co, or LM Studio (lmstudio.ai); set `MODEL_URL` and `MODEL`, then re-run the evaluation and security tests.

All people, requests and pilot data are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p8v7](../p8v7/) · [All lessons](../README.md) · [dv1 →](../dv1/)
