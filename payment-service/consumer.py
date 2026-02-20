import json
import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)
channel = connection.channel()

channel.exchange_declare(exchange='inventory', exchange_type='fanout')
channel.exchange_declare(exchange='payment', exchange_type='fanout')

channel.queue_declare(queue='payment_service')
channel.queue_bind(exchange='inventory', queue='payment_service')

def process_payment():
    return False  # toggle to True for success

def publish_event(event):
    channel.basic_publish(
        exchange='payment',
        routing_key='',
        body=json.dumps(event)
    )

def on_inventory_reserved(ch, method, properties, body):
    event = json.loads(body)

    if event["event_type"] != "InventoryReserved":
        return

    order_id = event["order_id"]

    if process_payment():
        publish_event({
            "event_type": "PaymentCompleted",
            "order_id": order_id
        })
    else:
        publish_event({
            "event_type": "PaymentFailed",
            "order_id": order_id
        })

channel.basic_consume(
    queue='payment_service',
    on_message_callback=on_inventory_reserved,
    auto_ack=True
)

print("Payment Service listening...")
channel.start_consuming()
