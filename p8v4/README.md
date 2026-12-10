# P8-V4 · Documentation and Handover

Stage 8 · Delivering Automation to the Business · lesson 77 of 88

*Write the handover pack for a nightly automation: an architecture note, a runbook built around the failures that will really happen, and a support model. Then test it: another engineer breaks and fixes it using only the pack, and finds two things the builder missed.*

**Book:** *Automation Engineering*, chapter P8-V4. The chapter explains the lesson and links to its video.

## Goal

Write a README that answers first-day questions, keep the architecture diagram as text next to the code, build a runbook from real failures, write an honest support model, and test the pack by having someone else use it alone.

## Before you start

- **Builds on:** P2-V8 (runbooks), P8-V3 (the hardened automation), P6-V3 (logs).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

This lab needs no files beyond `runs.log`, the log of the lesson's own run: you work with your own system and the commands in the task.

## Your task

**Write a handover pack that lets another engineer support your automation.**

Write a one-page README with a diagram, a runbook built from the failures that will really happen, and a support model: who, what, when, and when to stop it. Then break three things in the lab, and let someone else fix them using only your pack. Change whatever they trip over.

## Lab walkthrough

The README's table in the lesson shows the lab's own client names and scopes; never put secret values in a handover pack, only where they are kept. When you test the pack, sit next to your tester without speaking, and write down every moment they hesitate or search: each one is a missing line in the runbook.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
