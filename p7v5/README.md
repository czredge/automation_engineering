# P7-V5 · Agents: Planning, Tools and Limits

Stage 7 · AI Integration · lesson 68 of 88

*An agent decides its own next step: look up the ticket, search the knowledge base, write a draft. Give it limits and watch them work: a search that repeats until the step limit stops it, and a slow model stopped by the timeout. Then build the same job without an agent, and see why that's often the better choice.*

**Book:** *Automation Engineering*, chapter P7-V5. The chapter explains the lesson and links to its video.

## Goal

Build an agent loop with read-only tools, limit steps, total time and each model call, hand over to a person when a limit is hit, log every step, and decide when fixed steps in code beat an agent.

## Before you start

- **Builds on:** P2-V16 (workflows and agents), P7-V2 (tool calling), P7-V4 (the knowledge base).
- **Time:** about 2–3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Build an agent that drafts a ticket resolution in at most five steps, and log each step.**

Give it read-only tools and three limits: steps, total time, and each model call. Log every step, and try it on five tickets, including one with no article and one with a slow model. Then build the same job with fixed steps, and decide which one you would run in production.

## Lab walkthrough

The repeated search and the delay are scripted in `lab-mimic`; its README shows how to switch them on. For a real model, use a local server with a model that supports tool calling. Compare the two versions in a small table: drafts produced, handovers, model calls, total time and wrong articles, across the same five tickets. One earlier run in the lesson failed because of a bug in the stand-in itself; it was fixed and removed from the step log.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
