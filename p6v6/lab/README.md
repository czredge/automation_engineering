# Lab: change management and rollback

A workflow change shipped like code: a branch, a reviewed diff, tests against a staging copy, a change record, a traceable deploy, and a rollback you've practised.

`changes-repo.bundle` is the whole Git history from the video (`git clone changes-repo.bundle changes`).

```bash
python deploy.py workflows/access-request.json --diff      # drift check: is what runs what's in Git?
git checkout -b my-change    # edit access-request/*.js or build.py, then:
python access-request/build.py > workflows/access-request.json
git diff access-request/     # review the source, not 100 lines of JSON
python deploy.py workflows/access-request.json --staging && python tests/test_access.py
git checkout master && git merge --no-ff my-change && git tag v2
python deploy.py workflows/access-request.json             # refuses to deploy uncommitted changes; logs the commit
# rollback
git revert -m 1 --no-edit HEAD && python deploy.py workflows/access-request.json
python inflight.py <execution id>                          # which version did a run use?
```

## What the video found (real)

- One test failed because the test was wrong (a leaver's refusal should go to IT, not to the leaver).
- A test case that couldn't work (the lab's fault switch only breaks writes) left a fault behind; a real request later got one retried 503 from it.
- After deploying, the end-to-end check reported the new "refused" outcome as stuck: checks have to learn about new outcomes too.
- The first rollback command had a wrong option. Practise it before you need it.
- Reverting the merge removed the tests and the change record as well; they were restored.
- A request already waiting for approval finished on the version it started with: a rollback doesn't change runs in flight.
