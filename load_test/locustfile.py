from locust import HttpUser, task, between
import uuid


class RewardUser(HttpUser):
    host = "http://localhost:8000"
    wait_time = between(1, 2)

    @task
    def decide_reward(self):
        self.client.post("/reward/decide", json={
            "txn_id": str(uuid.uuid4()),
            "user_id": "u1",
            "merchant_id": "m1",
            "amount": 100,
            "txn_type": "PAYMENT",
            "ts": "2025-01-01T00:00:00"
        })