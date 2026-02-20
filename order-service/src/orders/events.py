import pika
import json
import time

def get_channel(retries=5, delay=2):
    """
    Connect to RabbitMQ with retry logic.
    """
    credentials = pika.PlainCredentials("admin", "admin")
    for attempt in range(1, retries + 1):
        try:
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host="rabbitmq",
                    port=5672,
                    credentials=credentials,
                    heartbeat=600,  # optional, avoid connection timeout
                    blocked_connection_timeout=300
                )
            )
            return connection.channel()
        except pika.exceptions.AMQPConnectionError:
            print(f"RabbitMQ not ready, retry {attempt}/{retries}...")
            time.sleep(delay)
    # If we reach here, fail hard
    raise Exception("Cannot connect to RabbitMQ after multiple retries")


def publish_order_created(order_data):
    channel = get_channel()
    channel.queue_declare(queue="order_created", durable=True)

    channel.basic_publish(
        exchange="",
        routing_key="order_created",
        body=json.dumps(order_data),
        properties=pika.BasicProperties(
            delivery_mode=2  # make message persistent
        )
    )

    print("OrderCreated event published:", order_data)
