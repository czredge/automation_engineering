# Stage 3 project: automate new-hire onboarding

Everything from this stage, together: an idempotent account sync with retries (PowerShell), one welcome email per hire (Python, Jinja2, a test mail server), a report that decides the result, a daily timer and an HR-file trigger (systemd), and an encrypted token that never appears in files or logs.

| File | What it is |
|---|---|
| `Sync-LabUsers.ps1` | accounts and groups: checks the department first, looks before acting, retries temporary errors |
| `welcome.py`, `welcome.txt.j2` | welcome emails, once the account and all groups are ready; a ledger makes sure each hire gets exactly one |
| `report.py` | one line per hire; exit 1 unless everyone is fully onboarded |
| `onboarding.service`, `.timer`, `onboarding-hr.path` | the job, daily at 06:30, and when HR saves the file |
| `onboarding.first-try.service` | the first version (the sync's failure stopped every welcome email) |
| `verify-onboarding.sh`, `check_accounts.py` | proves it: accounts and groups, one welcome each, a rerun that changes and sends nothing, schedule and trigger, no token leaks |
| `RUNBOOK.md`, `TIME-ESTIMATE.md` | for whoever runs it next, and for whoever approved it |
| `new-hires.csv`, `roles.psd1` | fictional HR file and roles |

Deliverables: scripts, settings, run logs (the journal), the before-and-after estimate, the runbook, and the verify output. These are examples for your practice lab: read them before you run them.
