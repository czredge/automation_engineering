# P1-V11 · AI as a Learning Assistant

**Stage 1: Systems Foundations** · Lesson 11 of 88

> AI can explain any error in seconds, and sometimes it is confidently wrong. Use AI to learn faster, then check its answer against real evidence.

## Goal

Ask AI assistants clear questions with the right context, test their answers against evidence from your system, and keep sensitive data out of them.

## Before you start

- **Builds on:** P1-V3 (nginx as a service), P1-V7 (troubleshooting method)
- **Time:** about 1 hour
- Work inside your practice lab VM (P1-V4).

## Your task

**Use AI to explain a lab error, then verify its explanation using local evidence.**

Take a snapshot of your lab VM. Then put a typo in an nginx directive and try to restart nginx. Ask an AI assistant about the error twice: first with a vague question, then with full context.

Check every claim against local evidence: `nginx -t`, `journalctl`, `ss`, and the file itself. Fix the typo, prove nginx works, and record which AI claims were right, which were wrong, and how you knew.

## Lab files

None needed: this lesson uses the practice lab you already have.

## Lab walkthrough

The lesson's task changes `listen 80 default_server;` to `lsten 80 default_server;` in `/etc/nginx/sites-enabled/default`. `sudo nginx -t` then reports `nginx: [emerg] unknown directive "lsten" in /etc/nginx/sites-enabled/default:22`; the line number depends on your file, so use the one your `nginx -t` reports. Fix it with `sudo sed -i 's/lsten 80 default/listen 80 default/' /etc/nginx/sites-enabled/default`, then run `sudo nginx -t` and restart the service.

A simple record table has three columns: the AI's claim, the evidence you checked, and whether the claim was right. Paste only lab output into the AI tool, never anything from a work system.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P1-V10](../p1v10/) · [All lessons](../README.md) · [P1-V12 →](../p1v12/)
