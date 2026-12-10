# CHANGE-001: refuse requests we can't take with a reply, not an error

- **What:** the Access request workflow answers requests it can't take (group not offered, no such account, disabled account, no approver, self-approval) with an email and an audit entry, instead of failing.
- **Why:** these ended as failed runs: the requester heard nothing, IT got an error alert for a normal outcome, and the monitor's success rate was wrong (75%).
- **Risk:** low to medium. Changes the first step every request goes through. A mistake could stop valid requests reaching approvers.
- **Tested:** staging copy, `tests/test_access.py`: 3 of 3 (refused disabled account, refused unknown account, valid request waits for its approver). Not covered: the directory being down.
- **Rollback:** `git revert` the merge, `python deploy.py workflows/access-request.json`. Previous version tagged `v1`. Expected time: under 2 minutes.
- **Watch after deploy:** the monitor's Access request success rate and alerts; one real request through to approval.

## Outcome
- Deployed to production; tests 3 of 3 there too. `verify.py` then flagged the new "refused" outcome as stuck: the end-to-end check had to learn about it (fixed).
- Rollback drill: `git revert -m 1` of the merge + deploy, 1 second once the command was right (the first try had a wrong option). Tests against production then failed as v1 should.
- Found in the drill: the revert also removed the tests and this record (restored); a request already waiting for approval (AR-76) finished on the version it started with; a fault left set by a dropped test hit a real request as one retried 503.
- Rolled forward again with `git revert` of the revert.
