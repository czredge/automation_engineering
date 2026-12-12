# P2-V10 · Understanding LLMs

Stage 2 · Automation and Ai · Lesson 22 of 88

*Ask an AI the same question twice and get two answers. Learn how LLMs really work, and watch missing context change the result.*

**Video:** this lesson's video is linked from chapter P2-V10 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Show how missing context changes an answer, and measure which context matters most.

## Before you start

**Builds on:** P2-V9 (generation), P1-V11 (the nginx typo)

**Before you start:** Lab folder `p2v10`. Time: about 1.5 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)

## Steps

1. Take a snapshot, then break nginx with the P1-V11 typo (`lsten`).
2. Start a new conversation with an AI assistant, so earlier messages don't leak in.
3. Ask in three rounds, and save each answer. Round 1: "Why won't my web server start?" Round 2: add the exact `sudo nginx -t` output. Round 3: add what you changed, and in which file.
4. Score each round, and estimate the tokens you added (characters ÷ 4):
 
| Round | Context added | Tokens (est.) | Correct? | Specific? | Testable in my lab? |
|---|---|---|---|---|---|
| 1 | None | 0 |  |  |  |
5. Fix the typo and verify, as in P1-V11.

## You're done when

- [ ] You have three scored answers, with token estimates.
- [ ] You've named the piece of context that made the biggest difference.

## If it doesn't work

- **Round 1 is already correct.** Some assistants guess well. Score it anyway: was it specific to your system, and could you test it?
- **The assistant remembers earlier chats.** Turn off memory for this test, or use a fresh account or project.

## About this kit

`WORKSHEET.md` has the three prompts, the scoring table, and the fix to verify at the end.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v9](../p2v9/) · [All lessons](../README.md) · [p2v11 →](../p2v11/)
