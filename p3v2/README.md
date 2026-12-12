# P3-V2 · PowerShell for Automation

Stage 3 · Automation Foundations · Lesson 33 of 88

*Create accounts for six new hires from a CSV with PowerShell 7 on Linux, then report what happened. Along the way, names with accents break the usernames, a failed row loses its department, and a whole API response arrives as one object.*

**Video:** this lesson's video is linked from chapter P3-V2 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Write a PowerShell script that creates fictional user accounts from a CSV and reports the result.

## Before you start

**Builds on:** P2-V1 (PowerShell basics), P1-V8 (accounts and groups), P3-V1 (new-hire setup)

**Before you start:** Lab folder `p3v2` (includes the new-hires CSV and the script). Time: about 2–3 hours.

## Files

This folder holds:

- [`New-LabUsers.first-try.ps1`](New-LabUsers.first-try.ps1)
- [`New-LabUsers.ps1`](New-LabUsers.ps1)
- [`WORKSHEET.md`](WORKSHEET.md)
- [`new-hires.csv`](new-hires.csv)
- [`roles.psd1`](roles.psd1)

## Steps

1. Install PowerShell 7 in your lab VM (the README links the instructions). Start the lab directory, the fictional users and groups this stage works on, and set its token for this shell; P3-V7 moves the token to a proper store. 
```
~/practice-lab/directory.sh          # once per boot: the directory on port 8100
export DIRECTORY_TOKEN="$(cat ~/.lab/directory-token)"
```
2. Run the first try. Note which rows fail and why, and what's missing from the failed rows in the report. 
```
pwsh ./New-LabUsers.first-try.ps1 -CsvPath ./new-hires.csv
```
3. Fix the username function: separate letters from their accents, remove the accent marks, lower-case it, and drop anything outside the allowed set. Test it on the two failing names first. Then run the fixed script on a fresh directory. 
```
pwsh ./New-LabUsers.ps1 -CsvPath ./new-hires.csv
```
4. Check every new account's groups with `Invoke-RestMethod` and `Where-Object`, using objects, not text. Save the response in a variable first.
5. Add two rows with names that need cleaning (accents, apostrophes, spaces), and note the usernames you get. Use `Get-Member` on the result objects, and write one line that lists only the failures, with their errors.
6. Run the script a second time, and write down what the report says. The next lessons make it safe to rerun.

## You're done when

- [ ] Every row of the CSV has an account with a safe username, and the report shows each row's result.
- [ ] Failed rows in the report keep their name and department.
- [ ] You've checked the groups with objects, and written down what the second run did.

## If it doesn't work

- **Rows fail with 422.** The username has characters the directory rejects, from accents or apostrophes. Clean it as in step 3.
- **`Where-Object` finds nothing, or everything.** `Invoke-RestMethod` sends a JSON array down the pipeline as one object. Save it in a variable, or wrap the call in parentheses, first.
- **The table is empty in a log or a scheduled run.** With no console, `Format-Table` has no width. Pipe it to `Out-String -Width 160`.

## About this kit

Creates accounts for new hires (fictional) in the lab's directory service, from a CSV, and reports what happened.

```bash
# PowerShell 7 runs on Linux, macOS and Windows: https://learn.microsoft.com/powershell/scripting/install/installing-powershell
# the lab directory: ~/practice-lab/directory.sh (P1-V4), then
export DIRECTORY_TOKEN=<your lab token>
pwsh ./New-LabUsers.ps1 -CsvPath ./new-hires.csv
```

| File | What it is |
|---|---|
| `new-hires.csv` | six fictional new hires |
| `roles.psd1` | groups for each department (a PowerShell data file) |
| `New-LabUsers.first-try.ps1` | the first version, with the two bugs from the video |
| `New-LabUsers.ps1` | the fixed version: safe usernames, the row kept for error reports, tables with an explicit width |
| `WORKSHEET.md` | the task |

Three things the video found:
- `Invoke-RestMethod` sends a JSON array down the pipeline as **one** object. Save it in a variable, or wrap the call in parentheses, before `Where-Object`.
- Inside `catch`, `$_` is the error, not the current row. Save the row first.
- With no console (a scheduled job, a log file), `Format-Table` has no width. Pipe it to `Out-String -Width 160`.

All names are fictional. These are examples for your practice lab: read them before you run them.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p3v1](../p3v1/) · [All lessons](../README.md) · [p3v3 →](../p3v3/)
