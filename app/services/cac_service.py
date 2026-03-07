from datetime import date
from app.core.cache import get, set

def cac_key(user_id):
    today = date.today().isoformat()
    return f"cac:{user_id}:{today}"

def get_current(user_id):
    value = get(cac_key(user_id))
    return int(value) if value else 0

def add_value(user_id, value):
    key = cac_key(user_id)
    current = get_current(user_id)
    set(key, current + value)