# Lab: errors, retries and idempotency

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
