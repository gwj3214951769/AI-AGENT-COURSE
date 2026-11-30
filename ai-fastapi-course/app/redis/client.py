import redis.asyncio as redis

from app.core.config import settings

# 这里我们创建了全局 Redis Client
redis_client = redis.from_url(
    settings.redis_url,
    encoding="utf-8",
    decode_responses=True,  # 表示 Redis 返回字符串，而不是 bytes。
)


async def close_redis():
    await redis_client.aclose()  # 用于关闭 Redis 连接 （ 异步 Redis 连接需要显式关闭）
    