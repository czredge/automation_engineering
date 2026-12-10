# P7-V2 · Tool Calling

Stage 7 · AI Integration · lesson 65 of 88

*Give a model one read-only tool, look up a ticket, and see what actually happens: an argument of the wrong type that crashes a naive loop, a bug in your own tool that the model reports as "ticket not found", and an answer that doesn't match what it looked up. Keep control in code, and trace every call.*

**Book:** *Automation Engineering*, chapter P7-V2. The chapter explains the lesson and links to its video.

## Goal

Describe a tool to a model, run tool calls under code control (an allowlist, argument checks, errors sent back, a round limit, a trace), find bugs through the trace, check answers against what was looked up, and keep two layers of permission.

## Before you start

- **Builds on:** P2-V16 (tool use and guardrails), P7-V1 (the model setup), P6-V2 (read-only clients).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `trace.jsonl`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Give the model a read-only "look up ticket" tool and trace each call it makes.**

Define the tool with a strict schema, and run it with an account that can only read. Check every call before it runs, send errors back instead of crashing, limit the rounds, and trace everything. Then ask five questions, one of them asking it to change something, and compare each answer with its trace.

## Lab walkthrough

`lab-mimic` speaks the OpenAI-compatible tool-calling API and is scripted to make real mistakes, such as a string where a number is expected. For a real model, set `MODEL_URL` and `MODEL` to a local server with a model that supports tool calling. Read `trace.jsonl` with a JSON tool, one line per call, next to the final answer, for each of your five questions.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
