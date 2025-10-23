from fastapi.testclient import TestClient
# Importing the TestClient to test FastAPI app
from app.main import app

client = TestClient(app)


def test_create_and_get_order():
    payload = {"customer_name": "Alice", "product": "Widget", "quantity": 2, "price": 9.99}
    r = client.post("/orders/", json=payload)
    assert r.status_code == 200
    data = r.json()
    assert "order_id" in data
    oid = data["order_id"]

    r2 = client.get(f"/orders/{oid}")
    assert r2.status_code == 200
    assert r2.json()["order"]["customer_name"] == "Alice"
