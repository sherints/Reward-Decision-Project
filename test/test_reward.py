import pytest
from app.services.reward_service import decide_reward


class DummyReq:
    def __init__(self):
        self.txn_id = "TXN1001"
        self.user_id = "USER1"
        self.merchant_id = "M1"
        self.amount = 100
        self.txn_type = "PAYMENT"


def test_reward_decision_structure():
    req = DummyReq()
    res = decide_reward(req)

    assert "decision_id" in res
    assert "reward_type" in res
    assert "xp" in res
    assert "reason_codes" in res


def test_deterministic_reward():
    req = DummyReq()

    res1 = decide_reward(req)
    res2 = decide_reward(req)

    assert res1["reward_type"] == res2["reward_type"]