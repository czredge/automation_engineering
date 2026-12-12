# P5-V6 · Event-Driven Automation

Stage 5 · Workflow Automation Platforms · Lesson 54 of 88

*HR announces one leaver, and three independent jobs react: disable the account, remove the groups, and open a ticket to collect the equipment. Then HR sends the same event again. Two jobs shrug it off; the third opens a duplicate ticket. Fix it, and catch a ticket to collect nothing on the way.*

**Video:** this lesson's video is linked from chapter P5-V6 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Make one "employee left" event trigger three cleanup jobs, each safe against duplicates.

## Before you start

**Builds on:** P5-V5 (RabbitMQ), P3-V6 (idempotency), P3-V1 (the leaver process)

**Before you start:** Lab folder `p5v6`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`dir_client.py`](dir_client.py)
- [`hr_events.py`](hr_events.py)
- [`job_account.py`](job_account.py)
- [`job_assets.py`](job_assets.py)
- [`job_assets_v1.py`](job_assets_v1.py)
- [`job_groups.py`](job_groups.py)
- [`jobs.sh`](jobs.sh)
- [`larkfield.py`](larkfield.py)
- [`publish_left.py`](publish_left.py)

## Steps

1. Give the test leaver some equipment first: move two assets to them through the asset API from P4-V6. Then start the three jobs, and publish a leaver: 
```
./jobs.sh start                  # job_account, job_groups and job_assets_v1, logging to jobs.log
python publish_left.py <username>
```
2. Note the order the jobs finished in, and whether it matters here.
3. Send the same event again, with the same event id, and note which jobs were fine and what the assets job did: 
```
python publish_left.py <username> <the same event id>
```
4. Switch to the fixed assets job. Send the same event again, then a new event for the same person, and check both are handled. Test both on purpose: the same event id, and a new id for the same person. 
```
./jobs.sh stop; ./jobs.sh start job_assets
```
5. Write down what happens if the job crashes between creating the ticket and recording it, and which is worse here: a rare duplicate ticket, or a lost one. Then what goes wrong if "employee.rehired" is processed before "employee.left", and how you'd guard against it.

## You're done when

- [ ] One event started all three jobs.
- [ ] A resent event, and a new event for the same person, each left exactly one ticket.
- [ ] No ticket is opened when there's nothing to collect.
- [ ] You've written how you'd handle events arriving in the wrong order.

## If it doesn't work

- **A resend opens a second ticket.** That's `job_assets_v1.py`. The fixed job remembers handled events and people.
- **Your "resend" behaves like a new event.** You published a new event id. Pass the original id as the second argument; the lesson's run made this mistake once.
- **A ticket is opened to collect 0 assets.** Check what there is to collect before opening a ticket, as the fixed job does.

## About this kit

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

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v5](../p5v5/) · [All lessons](../README.md) · [p5v7 →](../p5v7/)
