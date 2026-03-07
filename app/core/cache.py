# app/core/cache.py

redis_client = None 

def init_redis():
    global redis_client
    if redis_client is None:
        import redis
        redis_client = redis.Redis(host='localhost', port=6379, db=0)
    return redis_client

def get(key):
    r = init_redis()
    return r.get(key)

def set(key, value, expire=None):
    r = init_redis()
    r.set(key, value, ex=expire)