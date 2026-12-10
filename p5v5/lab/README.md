# Lab: queues and message brokers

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
