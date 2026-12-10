# P2-V16 · Workflows and Agents

Stage 2 · Automation and AI · lesson 28 of 88

*AI agents are powerful, and risky. Build a read-only lab health assistant that can look but never touch, with the guardrails built first.*

**Book:** *Automation Engineering*, chapter P2-V16. The chapter explains the lesson and links to its video.

## Goal

Choose between a workflow and an agent, explain how tool use works, enforce permissions in code, test guardrails directly, add human approval for changes, and keep an audit log of every tool call.

## Before you start

- **Builds on:** P2-V14 (AI APIs), P1-V7 (diagnosing a service).
- **Time:** about 3 hours.
- **Needs:** includes `lab_health_agent.py` and `test_policy.py`.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `lab_health_agent.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Build a read-only lab health assistant.**

Start from `lab_health_agent.py`. Run it with `--mock` and read the audit log. Add one read-only tool of your own, such as checking a certificate's expiry date, and add guardrail tests for it.

Break something in your lab, such as the port conflict, and see whether the assistant finds it. With a key and approval, run it for real. Then check its diagnosis against the evidence yourself.

## Lab walkthrough

`--mock` replaces the model with a scripted planner (a fixed sequence of four tool calls and a templated summary) behind a fake HTTP connection, so the real SDK, loop, policy and audit code all run. With a real model, the sequence of tool calls will vary.

Run the assistant as an unprivileged user, such as a new `labhealth` account. `ss -ltn` without `-p` needs no root; reading logs needs the right group (on Ubuntu, `adm` for `/var/log/syslog` and the nginx logs).

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
