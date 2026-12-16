from models import OrderRequest


def calculate_order_summary(raw_payload: dict) -> dict:
    order = OrderRequest.parse_obj(raw_payload)

    subtotal = sum(item.price * item.quantity for item in order.items)
    discount = subtotal * 0.10 if order.coupon_code == "SAVE10" else 0.0
    total = round(subtotal - discount, 2)

    serialized_items = [item.dict() for item in order.items]

    return {
        "customer_email": order.customer_email,
        "items": serialized_items,
        "subtotal": subtotal,
        "discount": discount,
        "total": total,
    }
