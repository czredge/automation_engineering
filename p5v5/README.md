# P5-V5 · Queues and Message Brokers

**Stage 5: Workflow Automation Platforms** · Lesson 53 of 88

> Put RabbitMQ between a webhook receiver and the workers, then kill a worker in the middle of its work. With automatic acknowledgments, four of five tickets vanish. With manual acknowledgments the queue keeps them, the interrupted ticket is redelivered, and an idempotency key stops it posting twice.

## Goal

Explain producers, queues, consumers and acknowledgments, publish durable, persistent messages with confirms, acknowledge only after the work is done, limit prefetch, combine redelivery with idempotency keys, use dead-letter queues, and survive a broker restart.

## Before you start

- **Builds on:** P4-V7 (queues and dead letters), P4-V9 (the worker), P4-V3 (idempotency keys)
- **Time:** about 3 hours
- Work inside your practice lab VM (P1-V4).

## Your task

**Put a queue between the webhook receiver and the workers, and survive a worker crash without losing a message.**

Kill an auto-ack worker first, and count what you lose. Then acknowledge only when the work is done, one message at a time, with an idempotency key, and kill it again. Finish with a message that goes to dead letters, and a broker restart.

## Lab files

Copy the [`lab/`](lab/) folder into your practice lab. Start with [`lab/README.md`](lab/README.md), then [`lab/WORKSHEET.md`](lab/WORKSHEET.md).

In `lab/`: `larkfield.py`, `mq.py`, `new_ticket.py`, `README.md`, `receiver_mq.py`, `register.py`, `worker.py`, `worker_v1.py`, `WORKSHEET.md`.

## Lab walkthrough

The RabbitMQ management page (by default on port 15672) shows each queue's ready and unacknowledged counts; watch them while you kill the worker. Use `kill -9` rather than Ctrl+C, so the worker gets no chance to clean up, which is the case you are testing. The lesson restarted the broker with `rabbitmqctl stop_app` and `start_app`; a full server restart behaves the same for durable queues and persistent messages.

## The full lesson

The video lesson and the full written chapter are in the book *Automation Engineering: The Companion Book to the Video Course*. **[Get the book](https://payhip.com/b/OuZG2)**.

*Lab use only: all data is fictional. Read each script before you run it, and never run these files against systems or accounts you don't own or have written permission to change.*

---

[← P5-V4](../p5v4/) · [All lessons](../README.md) · [P5-V6 →](../p5v6/)
