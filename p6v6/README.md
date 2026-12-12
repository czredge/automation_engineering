# P6-V6 · Change Management and Rollback

Stage 6 · Operating Automation Safely · Lesson 62 of 88

*Ship a real change to an approval workflow the careful way: Git, a reviewed diff, tests against a staging copy, a change record and a traceable deploy. Then a timed rollback drill finds what a drill should: the wrong command, tests that vanished with the revert, a leftover fault, and requests in flight that ignore the rollback.*

**Video:** this lesson's video is linked from chapter P6-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Ship a workflow change through review and testing, then roll it back cleanly.

## Before you start

**Builds on:** P2-V3 (Git), P2-V8 (change records), P5-V7 (reviewing workflows), P5-V8 (the access workflow)

**Before you start:** Lab folder `p6v6` (includes the Git history as a bundle). Time: about 3 hours.

## Files

This folder holds:

- [`CHANGE-001.md`](CHANGE-001.md)
- [`WORKSHEET.md`](WORKSHEET.md)
- [`access-request/build.py`](access-request/build.py)
- [`access-request/prepare.js`](access-request/prepare.js)
- [`access-request/sign.js`](access-request/sign.js)
- [`changes-repo.bundle`](changes-repo.bundle)
- [`deploy.py`](deploy.py)
- [`inflight.py`](inflight.py)
- [`tests/submit.py`](tests/submit.py)
- [`tests/test_access.py`](tests/test_access.py)
- [`verify.py`](verify.py)

## Steps

1. Put the workflow in Git as it runs today, and check for drift: 
```
python deploy.py workflows/access-request.json --diff
```
2. Make the change on a branch, rebuild the JSON, and review the source, not 100 lines of JSON: 
```
git checkout -b my-change
python access-request/build.py > workflows/access-request.json
git diff access-request/
```
3. Deploy to a staging copy that can't touch real data, and test. Write tests that prove the change, and one that would catch the old behavior. 
```
python deploy.py workflows/access-request.json --staging && python tests/test_access.py
```
4. Write the change record with the rollback steps first: what, why, risk, test evidence, rollback, and what to watch after.
5. Merge, tag, and deploy. `deploy.py` refuses uncommitted changes and logs the commit. Run the tests and the end-to-end check in production. 
```
git checkout master && git merge --no-ff my-change && git tag v2
python deploy.py workflows/access-request.json
```
6. Roll back, and time it. Show the old behavior is back, and find out which version a run in flight used: 
```
git revert -m 1 --no-edit HEAD && python deploy.py workflows/access-request.json
python inflight.py <execution id>
```
7. Roll forward again, and add what the drill found to the change record.

## You're done when

- [ ] The running workflow matches Git, and the change was reviewed as source.
- [ ] The tests passed on staging and in production, including the end-to-end check.
- [ ] You've rolled back, timed it, and recorded what the drill found.

## If it doesn't work

- **`git revert` on the merge fails.** Reverting a merge needs `-m 1`, which says which parent to keep. Practice it before you need it.
- **The revert also removed your tests and change record.** They came in with the merge. Restore them in a separate commit.
- **The end-to-end check calls a new outcome "stuck".** Checks have to learn about new outcomes too. Update every check that knows the process.

## About this kit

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

### What the video found (real)

- One test failed because the test was wrong (a leaver's refusal should go to IT, not to the leaver).
- A test case that couldn't work (the lab's fault switch only breaks writes) left a fault behind; a real request later got one retried 503 from it.
- After deploying, the end-to-end check reported the new "refused" outcome as stuck: checks have to learn about new outcomes too.
- The first rollback command had a wrong option. Practise it before you need it.
- Reverting the merge removed the tests and the change record as well; they were restored.
- A request already waiting for approval finished on the version it started with: a rollback doesn't change runs in flight.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p6v5](../p6v5/) · [All lessons](../README.md) · [p6v7 →](../p6v7/)
