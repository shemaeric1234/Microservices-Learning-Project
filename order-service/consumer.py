def update_order(order_id, status):
    print(f"Order {order_id} updated to {status}")

def handle_event(event):
    if event["event_type"] == "InventoryReserved":
        update_order(event["order_id"], "PENDING_PAYMENT")

    elif event["event_type"] == "PaymentCompleted":
        update_order(event["order_id"], "CONFIRMED")

    elif event["event_type"] in ["InventoryFailed", "PaymentFailed"]:
        update_order(event["order_id"], "CANCELLED")
