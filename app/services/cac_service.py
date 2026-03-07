from datetime import date,datetime
from app.core.cache import get, set


cac_store = {}

def _get_key(user_id,timestamp):
    # today = datetime.utcnow().date()
    txn_date = timestamp.strftime("%Y-%m-%d")
    return f"{user_id}:{txn_date}"

def get_current(user_id,timestamp):
    key = _get_key(user_id,timestamp)
    return cac_store.get(key, 0)

def add_value(user_id, value,timestamp):
    key = _get_key(user_id,timestamp)
    cac_store[key] = get_current(user_id,timestamp) + value