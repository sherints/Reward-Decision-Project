from pydantic import BaseModel
from datetime import datetime

class RewardRequest(BaseModel):
    txn_id: str
    user_id: str
    merchant_id: str
    amount: float
    txn_type: str
    ts: datetime