# P6-V2 · Token and Scope Hygiene

Stage 6 · Operating Automation Safely · lesson 58 of 88

*A job that only creates tickets had a token that could read them all, and quietly copy every new ticket to someone else's server. Split the shared OAuth client into one per automation with the smallest scopes, hit invalid_scope on the way, then run a real leak drill: a secret and a token pasted into chat, found, revoked and rotated.*

**Book:** *Automation Engineering*, chapter P6-V2. The chapter explains the lesson and links to its video.

## Goal

See what an over-scoped token can do, derive scopes from the calls each automation makes, give each automation its own OAuth client, bind credentials to their destination, run a leak drill (find, revoke, rotate), and understand token lifetimes and refresh tokens.

## Before you start

- **Builds on:** P4-V2 (OAuth and scopes), P6-V1 (one identity per automation).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `hd-clients.py`
- `debug_paste.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Reduce an integration to the minimum scopes and revoke a leaked token in the lab.**

List every call and the scope it needs. Give each automation its own client, asking only for that. Prove each one still works and is refused the rest. Then retire the shared client. Finally, run the leak drill: find it, revoke the token, rotate the secret, and time how long it took.

## Lab walkthrough

The full log is in `runs.log`. For this lesson, the lab help desk gained finer scopes, a `POST /oauth/revoke` endpoint and an auth log; `hd-clients.py` is its admin tool. The leak was re-enacted on purpose with `debug_paste.py`, using a real secret and token, which were then revoked and rotated, and the test tickets were closed afterwards.

Time the drill from the moment the paste appears to the moment both the token and the secret are refused. Then write the steps into the runbook, including every place that holds a copy of the secret.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
