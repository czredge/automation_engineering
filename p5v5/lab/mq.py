"""Connect to the lab's RabbitMQ and declare the queues this lesson uses."""
import pika
def connect():
    return pika.BlockingConnection(pika.ConnectionParameters("localhost"))
def declare(ch, durable=True):
    ch.exchange_declare("tickets.dead", "fanout", durable=True)
    ch.queue_declare("tickets.dead", durable=True)
    ch.queue_bind("tickets.dead", "tickets.dead")
    ch.queue_declare("tickets", durable=durable, arguments={"x-dead-letter-exchange": "tickets.dead"})
