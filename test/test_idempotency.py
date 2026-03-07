from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_idempotent_request():

    payload = {
        "txn_id": "TXN_IDEMP",
        "user_id": "USER1",
        "merchant_id": "M1",
        "amount": 100,
        "txn_type": "PAYMENT",
        "ts": "2026-03-07T10:00:00"
    }

    r1 = client.post("/reward/decide", json=payload)
    r2 = client.post("/reward/decide", json=payload)

    assert r1.json() == r2.json()