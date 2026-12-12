# CHANGE-002: the access workers get their own broker logins

- **What:** provisioner and auditor stop using the broker's default login (everything allowed) and use their own: the provisioner may read `access.provision` and publish to the `access` exchange; the auditor may read `access.audit`. Neither may create or delete anything. Image 1.1 (passive queue checks).
- **Why:** permission review: both workers could read, write and delete every queue.
- **Risk:** medium. A missing permission stops provisioning or auditing.
- **Test:** `prove.py` (every forbidden action refused), one request end to end, `verify.py` with 0 problems, monitor shows both consumers.
- **Rollback:** `git revert` this change in `deploy/`, `docker compose up -d` (image 1.0 and the old login come back). Target: under 5 minutes.

## Attempt 1 (rolled back)
- Deployed image 1.1: both workers crash-looped: `ACCESS_REFUSED - configure access to queue 'access.provision'`. A passive queue check still needs configure permission, and each worker checked both queues.
- The monitor alerted within 30 seconds (nobody consuming access.provision / access.audit). Rolled back by `git revert` + `docker compose up -d`: healthy again in 11 seconds.
- Fix (image 1.2): workers declare nothing; `predeploy.sh` now checks each login against its queue before deploying.
