# Worksheet: monitoring automations

**Task:** build a dashboard and an alert that fires when the automation stops running, not just when it fails.

1. For each automation, write down what "working" means in numbers: work waiting, someone taking it, runs succeeding, how often it should run.
2. Collect those numbers on a schedule and keep the history.
3. Alert on failures (failed runs, growing dead letters) and on silence (no consumer, no heartbeat). One message when it starts, one when it ends.
4. Show it on a dashboard: queues, success rates, run times, heartbeats, alerts.
5. Prove the silence alert: stop a worker that has nothing to do, and show the alert arrives anyway. Start it, and show it resolves.

**Hand in:** your rules file, a screenshot of the dashboard, and the alert and resolve messages from step 5.
