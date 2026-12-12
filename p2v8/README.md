# P2-V8 · Technical Communication

Stage 2 · Automation and Ai · Lesson 20 of 88

*The best fix is useless if nobody can repeat it. Write tickets, change records and runbooks with implementation, verification and rollback steps that people will actually follow.*

**Video:** this lesson's video is linked from chapter P2-V8 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Write implementation, verification, and rollback procedures that someone else can follow.

## Before you start

**Builds on:** P2-V3 (reviews), P2-V4 (the `lab-web` container)

**Before you start:** Lab folder `p2v8` (includes `change-record-template.md`). Time: about 2–3 hours.

## Files

This folder holds:

- [`change-record-template.md`](change-record-template.md)

## Steps

1. Open the folder's `change-record-template.md`. It includes a worked example: moving `lab-web` into its container.
2. Choose a real change in your lab, such as running `lab-web` from the P2-V4 container on port 80.
3. Write the implementation: numbered steps, each with the exact command and the expected result.
4. Write the verification, with evidence. For example:
 
```
curl -s -o /dev/null -w '%{http_code}\n' http://localhost   # expect 200
docker logs lab-web | tail -1                               # your request appears
```
5. Write the rollback, and test it before the change.
6. Swap with a classmate. They follow your procedure exactly, including the rollback, and note every place they got stuck or had to ask.
7. Fix those places, and commit the change record.

## You're done when

- [ ] A classmate completed your implementation, verification, and rollback without asking a question.
- [ ] Your change record is in Git.

## If it doesn't work

- **Your classmate asked questions.** Each question is a defect in the procedure. Add the missing command, expected result, or decision point.
- **Port 80 is already in use.** The nginx package from Stage 1 holds it. Your implementation must stop and disable it first, and your rollback must start it again.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p2v7](../p2v7/) · [All lessons](../README.md) · [p2v9 →](../p2v9/)
