# Lab: event-driven automation

One HR event, "employee.left", starts three independent cleanup jobs through a RabbitMQ fanout exchange: disable the account, remove the groups, open one ticket to collect the equipment. Every job has to be safe when the same event arrives twice, or a second event arrives for the same person.

```bash
./jobs.sh start                         # job_account, job_groups and the first job_assets_v1, logging to jobs.log
python publish_left.py <username>       # HR announces a leaver
python publish_left.py <username> <the same event id>     # HR sends it again (at-least-once delivery)
./jobs.sh stop; ./jobs.sh start job_assets                # the fixed assets job
```

| File | What it is |
|---|---|
| `hr_events.py` | the `hr.events` fanout exchange and one durable queue per job |
| `publish_left.py` | publishes an `employee.left` event (give an event id to resend the same event) |
| `job_account.py`, `job_groups.py` | naturally safe to repeat |
| `job_assets_v1.py` | the first try: a new ticket every time |
| `job_assets.py` | remembers handled events and people; no ticket when there's nothing to collect |
| `jobs.sh`, `dir_client.py`, `larkfield.py` | helpers |
| `WORKSHEET.md` | the task |

Needs the lab's directory (8100), help desk (8200), asset API (8500) and RabbitMQ. All people are fictional.
