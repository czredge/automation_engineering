# Value report: access assistant (4-week pilot)

**In one line:** access now takes a median of 1 working day instead of 3.5, with every change approved by the group's owner; the "which group?" target was missed. Recommend: keep it, and replace free-text requests for unclear cases with a short pick-list.

| measure | last quarter | pilot | target | |
|---|---|---|---|---|
| 1. request to access, median working days | 3.5 | **1** | 1 or less | met |
| 2. requests needing a "which group?" question | 22 of 70 (31%) | **6 of 32 (19%)** | 10% or less | missed |
| 3. changes without the group owner's approval | not tracked | **0** (checked from the directory's own log) | 0 | met |

**Why measure 2 was missed:** the 6 were genuinely unclear ("the shared folder", "what my team has"); the assistant correctly sent them to a person instead of guessing. A model won't fix vague requests; a pick-list of the four requestable groups would.

**Caveats**
- 32 requests in 4 weeks, January. The slowest took 4 days: a finance owner on vacation. Approval still depends on a person; add a deputy owner per group.
- The lab ran on a scripted stand-in model; it scored 20 of 20 on the test set after one prompt change. Re-run `evaluate.py` and `security_tests.py` on the production model before trusting that.
- 7 of 32 requests (it group, unclear, someone else's access) were still handled by hand, as designed.
- IT time is not estimated: the change always took a minute; the gain is waiting time, for the requester.

**Ask:** Hannah to approve keeping it; Dana to approve a deputy owner per group; Lee to add the pick-list to the request form.
