# P6-V3 · Audit Logs for Automations

Stage 6 · Operating Automation Safely · Lesson 59 of 88

*The directory's log knew which automation changed an account, but not who asked or why, so a smoke test looked exactly like a real leaver. Make every automation pass on who it's acting for and the request behind it, record before and after, catch the ones that don't, and keep the log for as long as it's needed.*

**Video:** this lesson's video is linked from chapter P6-V3 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Add structured audit logs to every action, and answer "who changed this account?" in one query.

## Before you start

**Builds on:** P6-V1 (one account per automation), P5-V8 (the audit trail), P5-V6 (events)

**Before you start:** Lab folder `p6v3`. Time: about 3 hours.

## Files

This folder holds:

- [`Sync-LabUsers.ps1`](Sync-LabUsers.ps1)
- [`WORKSHEET.md`](WORKSHEET.md)
- [`audit_archive.py`](audit_archive.py)
- [`auditlog.py`](auditlog.py)
- [`coverage.py`](coverage.py)
- [`dir_client.py`](dir_client.py)
- [`directory_service.py`](directory_service.py)
- [`job_account.py`](job_account.py)
- [`job_groups.py`](job_groups.py)
- [`publish_left.py`](publish_left.py)
- [`who_changed.py`](who_changed.py)

## Steps

1. Pick an account your automations changed, and try to answer with today's logs: which automation, for whom, and why? Time it, and write down what you had to guess.
2. Decide your fields: who, for whom, why (a request id and a reason), what (before and after), when, and the result.
3. Make every automation send them, including scripts people run by hand. The folder's offboarding jobs pass the HR event's sender on; `Sync-LabUsers.ps1` sends the HR file and the systemd run id; `auditlog.py` writes one JSON line per action.
4. Check coverage: changes per account with an empty "for whom" or request id. Fix everything it lists, deploy, and run it again. Expect zero. 
```
python coverage.py <since>
```
5. Answer the question from step 1 with one query, and follow the request id into the automation's own log: 
```
python who_changed.py <username>
```
6. Write a retention policy (how long live, how long archived, and where), and run the archive once. Keep the checksum. 
```
python audit_archive.py <before>
```

## You're done when

- [ ] The coverage query returns zero changes without "for whom" or a request id.
- [ ] One query answers who changed the account, for whom, under which request, and what changed.
- [ ] Your retention policy is written, and the archive was verified with its checksum.

## If it doesn't work

- **Coverage still lists changes after you fixed the script.** The service runs a deployed copy (`/opt/onboarding`), not your source. Deploy, then check again.
- **"On behalf of" says `it-ops`.** That's a team, not a person. Use a name.

## About this kit

Every change an automation makes should answer five questions: who did it (which account), for whom (the person or system it acted for), why (a request, event or ticket id, and a reason), what changed (before and after), and when.

The lab directory now accepts three headers and stores them with every change, along with the before and after values:
`X-On-Behalf-Of` (the person or source), `X-Request-Id` (the access request, HR event, run or incident), `X-Reason`.

```bash
python who_changed.py <username>       # one query: who, for whom, which request, what changed
python coverage.py <since>             # changes that arrived without saying who they were for or why
python audit_archive.py <before>       # retention: archive, checksum, verify, then delete from the live log
```

| File | What it is |
|---|---|
| `dir_client.py`, `job_account.py`, `job_groups.py`, `publish_left.py` | the offboarding jobs: the HR event now says who sent it, and the jobs pass it on |
| `auditlog.py` | one JSON line per action instead of free text |
| `Sync-LabUsers.ps1` | onboarding: sends the HR file and the systemd run id with every call |
| `directory_service.py` | the lab directory, for reference: how it records the context |

### What went wrong in the video

- The HR "employee left" event didn't say who sent it, so an account disabled by a smoke test looked exactly like a real leaver. Its groups also never came back when the account was re-enabled; only reading the log showed that.
- After changing the onboarding script, the coverage query still showed changes without context: the service runs a deployed copy (`/opt/onboarding`), not the source. Deploy, then check again.
- `it-ops` as "on behalf of" is a team, not a person. Use a name.

Archives here stay on the same machine. In real use, send them to storage the automations can't change or delete.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p6v2](../p6v2/) · [All lessons](../README.md) · [p6v4 →](../p6v4/)
