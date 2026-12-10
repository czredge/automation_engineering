# Stage project: production-ready automation

The stage 5 access-request process, run as if a real company depended on it.

| Deliverable | In this kit |
|---|---|
| Permission review | `permission_review.py` (reads what IS allowed: broker, directory, running containers) and `prove.py` (every forbidden action must be refused) |
| Audit queries | `who_granted.py <user> <group>`: one query across the directory log and the access audit trail, joined on the request id |
| Dashboards and alerts | the monitor from the monitoring lesson, `rules.yaml`: silence (no consumer) and failures (dead letters, failed runs) |
| Change record | `CHANGE-002.md`, including the failed first attempt |
| Rollback evidence | `deploy-repo.bundle` (`git clone deploy-repo.bundle deploy`): the change, its revert, and the second attempt |
| Runbook | `RUNBOOK.md` |

## Hand in

The same six things for your process, from real runs: review before and after, `prove.py` with 0 allowed, one audit query answered, both kinds of alert firing and resolving, a change record, and a rollback you timed.

**Judged on:** least privilege proven, not claimed; silence and failures both alert; a change can be rolled back in minutes; someone else could run it from your runbook.

## What happened in the video (real)

- The review found both workers on the broker's default login, allowed everything.
- CHANGE-002 gave them their own logins. The first deploy crash-looped: a passive queue check still needs configure permission. The monitor alerted in 30 seconds; the rollback took 11 seconds.
- Attempt 2 declares nothing, and `predeploy.sh` checks each login against its queue first.
- Grants made before the audit context existed can't be fully explained by the audit query: they show "(none recorded)".
