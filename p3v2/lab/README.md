# Lab: PowerShell for automation

Creates accounts for new hires (fictional) in the lab's directory service, from a CSV, and reports what happened.

```bash
# PowerShell 7 runs on Linux, macOS and Windows: https://learn.microsoft.com/powershell/scripting/install/installing-powershell
# the lab directory service (FastAPI): see the lab services kit, then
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
