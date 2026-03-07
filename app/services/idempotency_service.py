import json
from app.core.cache import get, set
from app.utils.policy_loader import load_policy

policy = load_policy()
TTL = policy["idempotency_ttl"]

def build_key(txn_id, user_id, merchant_id):
    return f"idem:v1:{txn_id}:{user_id}:{merchant_id}"

def get_existing(key):
    data = get(key)
    if data:
        return json.loads(data)
    return None

def store_result(key, result):
    set(key, json.dumps(result), TTL)