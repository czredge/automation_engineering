# P3-V6 · Errors, Retries and Idempotency

Stage 3 · Automation Foundations · Lesson 37 of 88

*An outage halfway through leaves a new hire with an account but no groups, and rerunning the script can't fix it. Rewrite it to look before it acts, add only what's missing, and retry only the errors that can go away on their own.*

**Video:** this lesson's video is linked from chapter P3-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Make the account script safe to run twice, and recover cleanly from a failure halfway through.

## Before you start

**Builds on:** P3-V2 (the account script), P2-V6 (idempotency)

**Before you start:** Lab folder `p3v6`. Time: about 3 hours.

## Files

This folder holds:

- [`New-LabUsers.ps1`](New-LabUsers.ps1)
- [`Sync-LabUsers.ps1`](Sync-LabUsers.ps1)
- [`WORKSHEET.md`](WORKSHEET.md)
- [`new-hires.csv`](new-hires.csv)
- [`roles.psd1`](roles.psd1)

## Steps

1. Set your lab token, reset the lab directory, and make it fail on purpose: five writes succeed, then three fail with 503. 
```
export DIRECTORY_TOKEN="$(cat ~/.lab/directory-token)"
curl -s -X POST localhost:8100/_lab/reset
curl -s -X POST localhost:8100/_lab/faults -H 'Content-Type: application/json' \
  -d '{"fail_after": 5, "fail_next": 3, "status": 503}'
```
2. Run the old script, and find the hire it left with an account but no groups. Run it again, and note why the rerun can't fix it (a 409). 
```
pwsh ./New-LabUsers.ps1 -CsvPath ./new-hires.csv
```
3. Run the new script. It looks first, creates only what's missing, adds only missing groups, and retries 429 and 5xx errors with backoff and jitter. Then run it once more. 
```
pwsh ./Sync-LabUsers.ps1 -CsvPath ./new-hires.csv
```
4. Set a short fault (`"fail_next": 2`), and time the run. Then set a long one (`"fail_next": 12`): note the exit code, and rerun after the fault is used up.
5. Answer the worksheet's questions, and write two sentences for a runbook: what to do when this script exits with 1.

**Evidence to keep**

Three runs side by side: the failed run with exit code 1, the recovery run listing Tom as `fixed`, and the final run with every hire `unchanged` and exit code 0.

## You're done when

- [ ] The old script has left one hire half done, and its rerun failed with a 409.
- [ ] `Sync-LabUsers.ps1` fixed that hire, and a second run reported every hire unchanged, with exit code 0.
- [ ] You can say which errors the script retries, which it doesn't, and why a 409 isn't one of them.
- [ ] Your runbook note says what to do when the script exits with 1.

## If it doesn't work

- **Whole users fail, instead of one hire left half done.** The fault is in the wrong place. Reset the directory and set `"fail_after": 5`. The lesson's first attempt used 7, which failed whole users; it's in the log too.
- **Runs still fail after the fault should be used up.** A fault from an earlier try may still be set. Reset with `/_lab/reset`, then set only the fault you want.

## About this kit

Makes the account script from the PowerShell lesson safe to run again, and able to recover from a failure halfway through.

```bash
export DIRECTORY_TOKEN=<your lab token>
# make the lab directory fail on purpose: 5 writes succeed, then 3 fail with 503
curl -s -X POST localhost:8100/_lab/reset
curl -s -X POST localhost:8100/_lab/faults -H 'Content-Type: application/json' -d '{"fail_after": 5, "fail_next": 3, "status": 503}'
pwsh ./New-LabUsers.ps1  -CsvPath ./new-hires.csv     # the old script: leaves an account with no groups
pwsh ./New-LabUsers.ps1  -CsvPath ./new-hires.csv     # ...and a rerun can't fix it (409)
pwsh ./Sync-LabUsers.ps1 -CsvPath ./new-hires.csv     # the new one: fixes it; run it again: all unchanged
```

| File | What it is |
|---|---|
| `New-LabUsers.ps1` | the script from the PowerShell lesson: create, then add groups; not safe to rerun |
| `Sync-LabUsers.ps1` | look first, create only what's missing, add only missing groups; retries 429/5xx with backoff and jitter; exit code 1 if anything failed |
| `new-hires.csv`, `roles.psd1` | the fictional new hires and groups per department |
| `WORKSHEET.md` | the task |

The fault switch (`/_lab/faults`) is part of the lab directory service, so you can practice failures on demand. These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v5](../p3v5/) · [All lessons](../README.md) · [p3v7 →](../p3v7/)
