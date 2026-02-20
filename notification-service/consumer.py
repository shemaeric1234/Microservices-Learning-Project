import pika
import json
import time

def get_channel():
    """
    Connect to RabbitMQ and return a channel.
    Retries a few times if RabbitMQ isn't ready yet.
    """
    retries = 5
    delay = 5  # seconds
    for attempt in range(1, retries + 1):
        try:
            credentials = pika.PlainCredentials("admin", "admin")
            connection = pika.BlockingConnection(
                pika.ConnectionParameters(
                    host="rabbitmq",
                    port=5672,
                    credentials=credentials
                )
            )
            channel = connection.channel()
            return channel
        except pika.exceptions.AMQPConnectionError:
            print(f"RabbitMQ not ready, retry {attempt}/{retries}...")
            time.sleep(delay)
    raise Exception("Cannot connect to RabbitMQ after multiple retries")


def callback(ch, method, properties, body):
    """
    This function will be called whenever a new message is received.
    """
    order_data = json.loads(body)
    print(f"🔔 Notification Service received order: {order_data}")

    # Acknowledge that message was processed
    ch.basic_ack(delivery_tag=method.delivery_tag)


def main():
    channel = get_channel()

    # Declare the same queue as the producer
    channel.queue_declare(queue="order_created", durable=True)

    print("Notification Service is waiting for messages from 'order_created' queue...")

    # Start consuming messages
    channel.basic_consume(
        queue="order_created",
        on_message_callback=callback
    )

    channel.start_consuming()


if __name__ == "__main__":
    main()
