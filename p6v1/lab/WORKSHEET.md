# Worksheet: service accounts and least privilege

**Task:** list every permission your automations use, remove the ones they don't need, and prove they still work.

1. Run an inventory. Which credentials are shared by more than one automation? Who can you tell apart in the logs today?
2. Give each automation its own account. Run each one the way it normally runs.
3. Write `permissions.yaml` with a reason for every permission. For each one, say whether you found it in the code, in the log, or both.
4. Apply it and run the smoke test. Then try a path that doesn't run every day (a new hire, a rare group) and show it works.
5. Retire the shared credential and show that nothing used it.
6. Do the same for the message broker: the inventory shows its default `guest` login is shared. Give each service its own user with only the queues and exchanges it needs.
7. Seal a break-glass account, use it once, and show the review reporting it. Rotate it afterwards.

**Hand in:** the inventory before and after, `permissions.yaml`, the smoke test output, and the review.
