# P4-V9 · Stage 4 Project: Connect Ticketing to Chat

Stage 4 · APIs and Integration · lesson 48 of 88

*Build the whole integration: signed webhooks in, a queue, a worker that posts to chat and links the message back to the ticket, and a reconcile job for anything missed. Then break it: chat fails three times, the receiver goes down, a forged webhook arrives. A check proves every urgent ticket reached chat exactly once.*

**Book:** *Automation Engineering*, chapter P4-V9. The chapter explains the lesson and links to its video.

## Goal

Design and build a complete integration, make a two-step worker safe to retry, test the failure paths first, break it for real, and prove with a check that nothing was lost or duplicated.

## Before you start

- **Builds on:** All of Stage 4.
- **Time:** about 10–15 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your project

**When a high-priority ticket is created, post it to the team chat channel and write the chat link back to the ticket.**

Draw the design, then write the tests for the failure paths before going live. Break it for real: chat failing, the receiver down, a forged webhook. Then prove it, and run everything twice. Hand in the code, the tests, a sequence diagram and the failure-handling evidence.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
