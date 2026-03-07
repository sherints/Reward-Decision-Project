from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

payload = {
 "txn_id":"t100",
 "user_id":"u1",
 "merchant_id":"m1",
 "amount":100,
 "txn_type":"PAY",
 "ts":"2025-01-01T00:00:00"
}

def test_idempotent():

    r1 = client.post("/reward/decide", json=payload)
    r2 = client.post("/reward/decide", json=payload)

    assert r1.json() == r2.json()