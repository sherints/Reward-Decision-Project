import redis
from cachetools import TTLCache

try:
    redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)
    redis_client.ping()
    USE_REDIS = True
except:
    USE_REDIS = False
    memory_cache = TTLCache(maxsize=10000, ttl=86400)

def get(key):
    if USE_REDIS:
        return redis_client.get(key)
    return memory_cache.get(key)

def set(key, value, ttl=86400):
    if USE_REDIS:
        redis_client.setex(key, ttl, value)
    else:
        memory_cache[key] = value