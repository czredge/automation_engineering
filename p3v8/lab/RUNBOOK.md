# Runbook: new-hire onboarding

**What it does:** for every row in `/srv/hr/new-hires.csv`: creates the directory account, adds the groups for the department (`roles.psd1`), sends one welcome email (copy to the manager), and reports who is fully onboarded.
**When it runs:** every day at 06:30 New York time (`onboarding.timer`), and whenever HR saves the file (`onboarding-hr.path`).
**Owner:** IT automation. **Input owner:** HR (the CSV).

## Is it working?
```bash
systemctl list-timers onboarding.timer
journalctl -u onboarding.service -n 40          # the last report: "N of M new hires fully onboarded"
```
The service fails (and shows as failed) whenever someone isn't fully onboarded. That's on purpose.

## A hire isn't done
| Report says | Cause | Fix |
|---|---|---|
| `unknown department` | the CSV has a department with no role | ask HR to correct the CSV, or add the department to `roles.psd1` (with its groups) |
| `account NO` / `groups NO` with 401 | the directory token was rotated | store the new token: `systemd-creds encrypt --name=directory-token - /etc/credstore.encrypted/directory-token` |
| `account NO` / `groups NO` with 503 | the directory is down | nothing; the next run (daily, or when HR saves) finishes the job. Run now: `systemctl start onboarding.service` |
| `welcome NO`, account and groups ok | the mail server is down | as above; the welcome is sent once the account is ready, never twice |

## Never
- Don't delete `/var/lib/onboarding/welcome-sent.txt`: it's what stops duplicate welcome emails.
- Don't put the token in the unit file or a script. Check with `./verify-onboarding.sh`.
