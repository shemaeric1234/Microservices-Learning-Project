import json
import pika

connection = pika.BlockingConnection(
    pika.ConnectionParameters(host='localhost')
)
channel = connection.channel()

channel.exchange_declare(exchange='orders', exchange_type='fanout')
channel.exchange_declare(exchange='inventory', exchange_type='fanout')

channel.queue_declare(queue='inventory_service')
channel.queue_bind(exchange='orders', queue='inventory_service')

def has_stock(product_id, quantity):
    return quantity <= 5  # simple lab rule

def reserve_stock(product_id, quantity):
    print(f"Stock reserved for product {product_id}")

def publish_event(exchange, event):
    channel.basic_publish(
        exchange=exchange,
        routing_key='',
        body=json.dumps(event)
    )

def on_order_created(ch, method, properties, body):
    event = json.loads(body)
    order_id = event["order_id"]
    product_id = event["items"][0]["product_id"]
    quantity = event["items"][0]["quantity"]

    if has_stock(product_id, quantity):
        reserve_stock(product_id, quantity)
        publish_event("inventory", {
            "event_type": "InventoryReserved",
            "order_id": order_id,
            "product_id": product_id,
            "quantity": quantity
        })
    else:
        publish_event("inventory", {
            "event_type": "InventoryFailed",
            "order_id": order_id
        })

channel.basic_consume(
    queue='inventory_service',
    on_message_callback=on_order_created,
    auto_ack=True
)

print("Inventory Service listening...")
channel.start_consuming()
