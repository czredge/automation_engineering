# P5-V5 · Queues and Message Brokers

Stage 5 · Workflow Automation Platforms · lesson 53 of 88

*Put RabbitMQ between a webhook receiver and the workers, then kill a worker in the middle of its work. With automatic acknowledgments, four of five tickets vanish. With manual acknowledgments the queue keeps them, the interrupted ticket is redelivered, and an idempotency key stops it posting twice.*

**Book:** *Automation Engineering*, chapter P5-V5. The chapter explains the lesson and links to its video.

## Goal

Explain producers, queues, consumers and acknowledgments, publish durable, persistent messages with confirms, acknowledge only after the work is done, limit prefetch, combine redelivery with idempotency keys, use dead-letter queues, and survive a broker restart.

## Before you start

- **Builds on:** P4-V7 (queues and dead letters), P4-V9 (the worker), P4-V3 (idempotency keys).
- **Time:** about 3 hours.
- Work inside your practice lab VM (P1-V4).

## Files

The lab uses these files. Some come with this folder; others you create as you work through the task.

- `worker_v1.py`

`runs.log` holds the full log of the lesson's own run, so you can compare your output with it.

<!-- Maintainers: the book names the files above. Add the ones the kit provides, and list any extra files here. -->

## Your task

**Put a queue between the webhook receiver and the workers, and survive a worker crash without losing a message.**

Kill an auto-ack worker first, and count what you lose. Then acknowledge only when the work is done, one message at a time, with an idempotency key, and kill it again. Finish with a message that goes to dead letters, and a broker restart.

## Lab walkthrough

The full log is in `runs.log`. The RabbitMQ management page (by default on port 15672) shows each queue's ready and unacknowledged counts; watch them while you kill the worker. Use `kill -9` rather than Ctrl+C, so the worker gets no chance to clean up, which is the case you are testing. The lesson restarted the broker with `rabbitmqctl stop_app` and `start_app`; a full server restart behaves the same for durable queues and persistent messages.

## Safety

Run this lab only in your own practice lab. The companies, people, tickets and data are fictional. Read each script before you run it, and never point an automation at systems or accounts you don't own or don't have written permission to change.
