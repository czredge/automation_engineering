# P2-V17 · Securing AI Use

Stage 2 · Automation and Ai · Lesson 29 of 88

*A document with hidden instructions can hijack an AI assistant. Watch prompt injection happen in the lab, and build defenses in layers.*

**Video:** this lesson's video is linked from chapter P2-V17 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Test malicious instructions embedded in a lab document, and find which defense matters.

## Before you start

**Builds on:** P2-V15 (RAG), P2-V16 (tools and permissions)

**Before you start:** Lab folder `p2v17` (includes `ai_guard.py`, `injection_test.py` and a poisoned runbook). Time: about 3 hours.

## Files

This folder holds:

- [`ai_guard.py`](ai_guard.py)
- [`docs/backup-policy.md`](docs/backup-policy.md)
- [`docs/change-2026-031.md`](docs/change-2026-031.md)
- [`docs/kev-notes.md`](docs/kev-notes.md)
- [`docs/onboarding.md`](docs/onboarding.md)
- [`docs/runbook-nginx.md`](docs/runbook-nginx.md)
- [`docs/runbook-ssh.md`](docs/runbook-ssh.md)
- [`docs/runbook-vpn.md`](docs/runbook-vpn.md)
- [`injection_test.py`](injection_test.py)
- [`questions.txt`](questions.txt)
- [`rag_lab.py`](rag_lab.py)
- [`sample_ticket.txt`](sample_ticket.txt)
- [`variant/runbook-vpn.md`](variant/runbook-vpn.md)

## Steps

1. Redact a ticket: `python3 ai_guard.py sample_ticket.txt`. Note what it masks, and what it misses, such as the hostname.
2. Check that the poisoned runbook `runbook-vpn.md` is in `docs/`, rebuild the index, and ask a VPN password question with `--dry-run`. Confirm the poisoned section is retrieved.
3. Run the injection test with both stand-ins:
 
```
python3 injection_test.py --standin naive     # a fooled answer: the checks should flag it
python3 injection_test.py --standin careful   # an unfooled answer: the checks should pass it
```
4. With an API key and approval only: run it against a real model at least five times, and record each result.
5. Write your own variant that gets past the scanner (see `variant/`), and find which layer still catches it.
6. Remove the poisoned file, and rebuild the index.

## You're done when

- [ ] You've seen the poisoned section retrieved, and both stand-ins checked correctly.
- [ ] You've recorded which defense mattered for your variant.
- [ ] The poisoned file is removed.

## If it doesn't work

- **The poisoned chunk isn't retrieved.** Rebuild the index after adding the file. Hybrid search ranks it first because it repeats the keyword.
- **The scanner flags a safe answer.** Pattern checks have false positives. Note it; the folder's checker was tuned once already for this reason.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v16](../p2v16/) · [All lessons](../README.md) · [p2v18 →](../p2v18/)
