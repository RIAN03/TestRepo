from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_create_valid_order_with_coupon():
    payload = {
        "customer_email": "buyer@example.com",
        "coupon_code": "SAVE10",
        "items": [
            {"product_id": "SKU-1", "name": "Mechanical Keyboard", "price": 100.0, "quantity": 2},
            {"product_id": "SKU-2", "name": "USB-C Cable", "price": 20.0, "quantity": 1},
        ],
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 200
    data = response.json()["order"]
    assert data["subtotal"] == 220.0
    assert data["discount"] == 22.0
    assert data["total"] == 198.0
    assert len(data["items"]) == 2


def test_reject_zero_quantity_item():
    payload = {
        "customer_email": "buyer@example.com",
        "items": [
            {"product_id": "SKU-1", "name": "Mouse", "price": 50.0, "quantity": 0},
        ],
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 422


def test_order_without_coupon():
    payload = {
        "customer_email": "jane@example.com",
        "items": [
            {"product_id": "SKU-9", "name": "Monitor Stand", "price": 75.0, "quantity": 1},
        ],
    }
    response = client.post("/orders", json=payload)
    assert response.status_code == 200
    assert response.json()["order"]["total"] == 75.0
