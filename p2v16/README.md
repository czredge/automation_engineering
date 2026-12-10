# P2-V16 · Workflows and Agents

**Stage 2: Automation and AI** · Lesson 28 of 88

> AI agents are powerful, and risky. Build a read-only lab health assistant that can look but never touch, with the guardrails built first.

## Goal

Choose between a workflow and an agent, explain how tool use works, enforce permissions in code, test guardrails directly, add human approval for changes, and keep an audit log of every tool call.

## Before you start

- **Builds on:** P2-V14 (AI APIs), P1-V7 (diagnosing a service)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Build a read-only lab health assistant.**

Start from `lab_health_agent.py`. Run it with `--mock` and read the audit log. Add one read-only tool of your own, such as checking a certificate's expiry date, and add guardrail tests for it.

Break something in your lab, such as the port conflict, and see whether the assistant finds it. With a key and approval, run it for real. Then check its diagnosis against the evidence yourself.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md).

In `lab/`: `lab_health_agent.py`, `README.md`, `test_policy.py`.

## Lab walkthrough

`--mock` replaces the model with a scripted planner (a fixed sequence of four tool calls and a templated summary) behind a fake HTTP connection, so the real SDK, loop, policy and audit code all run. With a real model, the sequence of tool calls will vary.

Run the assistant as an unprivileged user, such as a new `labhealth` account. `ss -ltn` without `-p` needs no root; reading logs needs the right group (on Ubuntu, `adm` for `/var/log/syslog` and the nginx logs).

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V15](../p2v15/) · [All lessons](../README.md) · [P2-V17 →](../p2v17/)
