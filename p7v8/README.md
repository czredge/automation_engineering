# P7-V8 · Evaluating AI Workflows

Stage 7 · AI Integration · lesson 71 of 88

*Three tickets looked right, so the prompt must be fine? Build a 30-ticket test set labeled by a person, score category, priority and the article each draft cites, then change the prompt and see exactly what it fixed. Then make a change that raises the score and still breaks two good answers.*

**Book:** *Automation Engineering*, chapter P7-V8. The chapter explains the lesson and links to its video.

## Goal

Build a labeled test set, run a baseline and read every miss, make one change at a time and compare ticket by ticket, weigh what a change fixed against what it broke, account for variation in real models, and use the same set to choose a model.

## Before you start

- **Builds on:** P2-V18 (evaluation), P7-V1 to P7-V4 (the workflow being measured).
- **Time:** about 3–4 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Build a 30-ticket test set and measure classification and draft quality before and after a prompt change.**

Label 30 tickets. Run a baseline, and read every miss: is it the workflow, or the label? Make one change, and compare ticket by ticket. Then make one more, and decide, in writing, whether what it fixed is worth what it broke.

## Lab walkthrough

The numbers in the lesson are `lab-mimic`'s: it classes VPN tickets as access unless the prompt says otherwise, and it is deterministic. The test set should look like your real tickets; remove names and personal details before copying real tickets into it. The draft check only asks whether the draft cites the right article; for wording and tone, have a person rate a sample of drafts too, as with P2-V18's rubric.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
