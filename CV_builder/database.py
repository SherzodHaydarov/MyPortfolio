import redis
import json

class RedisDB:
    def __init__(self, host='localhost', port=6379):
        self.r = redis.Redis(host=host, port=port, decode_responses=True)

    def save_cv(self, cv_id: str, data: dict, expire: int = 3600):
        self.r.setex(f"cv:{cv_id}", expire, json.dumps(data))

    def get_cv(self, cv_id: str):
        data = self.r.get(f"cv:{cv_id}")
        return json.loads(str(data)) if data else None

db = RedisDB()