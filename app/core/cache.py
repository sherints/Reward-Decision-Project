# app/core/cache.py

import time

cache_store = {}

def get(key):
    item = cache_store.get(key)

    if not item:
        return None

    value, expiry = item

    if expiry and expiry < time.time():
        del cache_store[key]
        return None

    return value


def set(key, value, ttl=None):
    expiry = time.time() + ttl if ttl else None
    cache_store[key] = (value, expiry)