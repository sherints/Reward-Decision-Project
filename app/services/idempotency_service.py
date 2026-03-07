import json
from app.core.cache import get, set

TTL = 86400

def build_key(txn_id, user_id, merchant_id):
    return f"idem:{txn_id}:{user_id}:{merchant_id}"

def get_existing(key):
    data = get(key)
    if data:
        return json.loads(data)
    return None

def store_result(key, result):
    set(key, json.dumps(result), TTL)