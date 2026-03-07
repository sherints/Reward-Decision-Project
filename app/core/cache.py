import redis,time


cache_store = {}

try:
    r = redis.Redis(
        host="localhost",
        port=6379,
        decode_responses=True
    )
    
    # test connection
    r.ping()
    redis_available = True
    print("✅ Redis connected")

except Exception:
    redis_available = False
    print("⚠️ Redis not available, using in-memory cache")


def get(key):
    if redis_available:
        return r.get(key)
    else:
        item = cache_store.get(key)

        if not item:
            return None

        value, expiry = item

        if expiry and expiry < time.time():
            del cache_store[key]
            return None

        return value


def set(key, value, ttl=None):
    if redis_available:
        r.set(key, value, ex=ttl)
    else:
        expiry = time.time() + ttl if ttl else None
        cache_store[key] = (value, expiry)




    