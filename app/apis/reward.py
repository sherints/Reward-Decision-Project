from fastapi import APIRouter
from app.models.request import RewardRequest
from app.models.response import RewardResponse
from app.services.reward_service import decide_reward
from app.services.idempotency_service import *

router = APIRouter()

@router.post("/reward/decide", response_model=RewardResponse)
def reward_decide(req: RewardRequest):

    key = build_key(req.txn_id, req.user_id, req.merchant_id)

    existing = get_existing(key)

    if existing:
        return existing

    result = decide_reward(req)

    store_result(key, result)

    return result