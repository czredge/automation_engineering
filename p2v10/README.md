# P2-V10 · Understanding LLMs

**Stage 2: Automation and AI** · Lesson 22 of 88

> Ask an AI the same question twice and get two answers. Learn how LLMs really work, and watch missing context change the result.

## Goal

Explain tokens, the context window, training and the knowledge cutoff, and inference, and show how adding the right context turns a generic answer into a specific one.

## Before you start

- **Builds on:** P2-V9 (generation), P1-V11 (the nginx typo)
- **Time:** about 1.5 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Show how missing context changes an answer.**

In your lab, break nginx with a typo, as in P1-V11. Then start a new conversation with an AI assistant and ask in three rounds: the bare question, then with the `nginx -t` output, then with what you changed.

Record each answer and score it: was it correct, specific, and testable in your lab? Estimate the tokens you added each round, and note which piece of context made the biggest difference.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

Start a fresh conversation for the experiment, so that earlier messages don't leak context between rounds. For token estimates, the rule of about four characters per token is good enough; for exact counts, use your provider's tokenizer tool or token-counting API. A simple score sheet has three yes-or-no columns (correct, specific, testable) and one row per round.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P2-V9](../p2v9/) · [All lessons](../README.md) · [P2-V11 →](../p2v11/)
