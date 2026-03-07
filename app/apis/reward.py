from fastapi import APIRouter
from app.models.request import RewardRequest
from app.services.reward_service import decide_reward
from app.services.idempotency_service import *

router = APIRouter()

@router.post("/reward/decide")
def reward_decide(req: RewardRequest):

    key = build_key(req.txn_id, req.user_id, req.merchant_id)

    existing = get_existing(key)

    if existing:
        return existing

    result = decide_reward(req)

    store_result(key, result)

    return result