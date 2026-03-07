from datetime import date
from app.core.cache import get, set
from datetime import datetime

cac_store = {}

def _get_key(user_id):
    today = datetime.utcnow().date()
    return f"{user_id}:{today}"

def get_current(user_id):
    key = _get_key(user_id)
    return cac_store.get(key, 0)

def add_value(user_id, value):
    key = _get_key(user_id)
    cac_store[key] = get_current(user_id) + value