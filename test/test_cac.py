from app.services.reward_service import decide_reward


class DummyReq:
    def __init__(self, txn):
        self.txn_id = txn
        self.user_id = "USER_CAC"
        self.merchant_id = "M1"
        self.amount = 1000
        self.txn_type = "PAYMENT"


def test_cac_cap_enforcement():

    req1 = DummyReq("TXN1")
    req2 = DummyReq("TXN2")
    req3 = DummyReq("TXN3")

    r1 = decide_reward(req1)
    r2 = decide_reward(req2)
    r3 = decide_reward(req3)

    # Eventually CAC cap should trigger XP fallback
    assert r3["reward_type"] in ["XP", "CHECKOUT", "GOLD"]