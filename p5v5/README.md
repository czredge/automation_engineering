# P5-V5 · Queues and Message Brokers

Stage 5 · Workflow Automation Platforms · Lesson 53 of 88

*Put RabbitMQ between a webhook receiver and the workers, then kill a worker in the middle of its work. With automatic acknowledgments, four of five tickets vanish. With manual acknowledgments the queue keeps them, the interrupted ticket is redelivered, and an idempotency key stops it posting twice.*

**Video:** this lesson's video is linked from chapter P5-V5 of the [*Automation Engineering* companion book](https://payhip.com/b/OuZG2).

## Goal

Put a queue between the webhook receiver and the workers, and survive a worker crash without losing a message.

## Before you start

**Builds on:** P4-V7 (queues and dead letters), P4-V9 (the worker), P4-V3 (idempotency keys)

**Before you start:** Lab folder `p5v5`. Time: about 3 hours.

## Files

This folder holds:

- [`WORKSHEET.md`](WORKSHEET.md)
- [`larkfield.py`](larkfield.py)
- [`mq.py`](mq.py)
- [`new_ticket.py`](new_ticket.py)
- [`receiver_mq.py`](receiver_mq.py)
- [`register.py`](register.py)
- [`worker.py`](worker.py)
- [`worker_v1.py`](worker_v1.py)

## Steps

1. Install RabbitMQ (your OS packages, or conda-forge's `rabbitmq-server`), start it, and enable the management page on port 15672 (`rabbitmq-plugins enable rabbitmq_management`). Start the receiver, and queue five tickets: 
```
rabbitmq-server &
pip install pika fastapi uvicorn requests
uvicorn receiver_mq:app --port 8400 &
python register.py http://localhost:8400/hooks/tickets
for t in one two three four five; do python new_ticket.py "$t"; done
rabbitmqctl list_queues name messages
```
2. Run the first-try worker, and kill it with `kill -9`, not Ctrl+C, so it gets no chance to clean up. Watch the queue's ready and unacknowledged counts while you do. Count what reached chat, and what's left. 
```
python worker_v1.py & sleep 4.5; kill -9 %%
```
3. Queue five more, and do the same with the fixed worker. Then start it again, and find the message marked "redelivered": 
```
python worker.py & sleep 5; kill -9 %%
python worker.py
```
4. Make chat return 400 once (the lab faults endpoint), and create a ticket. Find the message in the dead-letter queue, `tickets.dead`.
5. Stop the worker, queue two messages, and restart the broker (`rabbitmqctl stop_app`, then `start_app`). Check they're still there, and name the two settings that made sure of it.

## You're done when

- [ ] You've counted what `worker_v1.py` lost when killed.
- [ ] With `worker.py`, nothing was lost, and the redelivered message didn't post twice.
- [ ] A 4xx went to dead letters, and queued messages survived a broker restart.

## If it doesn't work

- **Four of five messages vanish when the worker dies.** It used `auto_ack=True` with no prefetch limit, so it took them all at once. Acknowledge after the work is done, with prefetch 1.
- **Messages are gone after a broker restart.** The queue must be durable and the messages persistent. Both are set in `mq.py` and `receiver_mq.py`.

## About this kit

Puts RabbitMQ between the webhook receiver and the workers, then kills a worker halfway through and shows nothing is lost.

```bash
# RabbitMQ: install from your OS packages or conda-forge (rabbitmq-server), then:
rabbitmq-server &                       # AMQP on 5672; management UI on 15672 after: rabbitmq-plugins enable rabbitmq_management
pip install pika fastapi uvicorn requests

uvicorn receiver_mq:app --port 8400 &
python register.py http://localhost:8400/hooks/tickets
for t in 'one' 'two' 'three' 'four' 'five'; do python new_ticket.py "$t"; done
rabbitmqctl list_queues name messages

python worker_v1.py & sleep 4.5; kill -9 %%      # the first try: count what reached chat
python worker.py & sleep 5; kill -9 %%           # manual ack: count what's still in the queue
python worker.py                                  # finishes the rest; the interrupted one is redelivered
```

| File | What it is |
|---|---|
| `mq.py` | connection, and the queues: `tickets` (durable, dead letters to `tickets.dead`) |
| `receiver_mq.py` | verifies webhooks, publishes persistent messages with publisher confirms, answers 202 |
| `worker_v1.py` | the first try: `auto_ack=True` |
| `worker.py` | manual ack after the work is done, prefetch 1, idempotency key, dead letters for 4xx, requeue for 5xx |
| `register.py`, `new_ticket.py`, `larkfield.py` | helpers from the webhooks lesson |
| `WORKSHEET.md` | the task |

All tickets are fictional.

## Safety

Run this lab only in your own practice lab. The names, addresses, and data are fictional. Read every script before you run it: the lab files are teaching examples, some deliberately broken, and some change accounts or settings. Never point them at systems or accounts you don't own or have written permission to change.

---

[← p5v4](../p5v4/) · [All lessons](../README.md) · [p5v6 →](../p5v6/)
