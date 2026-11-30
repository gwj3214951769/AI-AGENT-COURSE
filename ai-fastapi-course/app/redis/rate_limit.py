from redis.asyncio import Redis

from app.core.config import settings
from app.redis.keys import rate_limit_key


async def check_rate_limit(
    redis: Redis,
    user_id: str,
    api_name: str,
) -> tuple[bool, int, int]:
    key = rate_limit_key(user_id=user_id, api_name=api_name)

    # incr(key) 是 Redis 的 INCR 原子自增：把 key 的整数值 +1，返回自增后的新值
    # key不存在 先初始化为 0，再 +1（不存在就创建 key，值设为 "1"）
    current = await redis.incr(key)  

    if current == 1:  
        # 设置过期时间
        await redis.expire(key, settings.rate_limit_window_seconds)

    # 查询 key 还剩多少秒过期  返回值: > 0 剩余秒数; -1 key存在，但没设过期时间（永久）; -2 key不存在
    ttl = await redis.ttl(key)

    allowed = current <= settings.rate_limit_max_requests

    return allowed, current, ttl