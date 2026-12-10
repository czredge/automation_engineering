# Lab: audit logs for automations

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

## What went wrong in the video

- The HR "employee left" event didn't say who sent it, so an account disabled by a smoke test looked exactly like a real leaver. Its groups also never came back when the account was re-enabled; only reading the log showed that.
- After changing the onboarding script, the coverage query still showed changes without context: the service runs a deployed copy (`/opt/onboarding`), not the source. Deploy, then check again.
- `it-ops` as "on behalf of" is a team, not a person. Use a name.

Archives here stay on the same machine. In real use, send them to storage the automations can't change or delete.
