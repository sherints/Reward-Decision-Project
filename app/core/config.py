import redis
from cachetools import TTLCache
from app.utils.policy_loader import load_policy

policy = load_policy()
TTL = policy["idempotency_ttl"]
try:
    redis_client = redis.Redis(host="localhost", port=6379, decode_responses=True)
    redis_client.ping()
    USE_REDIS = True
except:
    USE_REDIS = False
    memory_cache = TTLCache(maxsize=10000, ttl=TTL)

def get(key):
    if USE_REDIS:
        return redis_client.get(key)
    return memory_cache.get(key)

def set(key, value, ttl=TTL):
    if USE_REDIS:
        redis_client.setex(key, ttl, value)
    else:
        memory_cache[key] = value