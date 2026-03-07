from app.services.reward_service import decide_reward

class MockReq:
    txn_id="t1"
    user_id="u1"
    merchant_id="m1"
    amount=100
    txn_type="PAY"
    ts="2025-01-01"

def test_xp_calculation():

    res = decide_reward(MockReq())

    assert res["xp"] > 0