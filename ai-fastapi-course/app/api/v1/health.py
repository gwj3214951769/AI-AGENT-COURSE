from fastapi import APIRouter, HTTPException, Depends
from app.core.config import Settings
from app.dependencies.settings import get_app_settings

from redis.asyncio import Redis
from app.dependencies.redis import get_redis_client

router = APIRouter()

async def get_request_source() -> str:
    return "我有一个请求源"


# @router.get("/health")
# async def health(source: str = Depends(get_request_source)):
#     return {"status": "ok", "version": "0.162.0", "service": "ai-fastapi-course", "source": source}

@router.get("/health")
async def health(settings: Settings = Depends(get_app_settings), source: str = Depends(get_request_source)):
    return {"status": "ok", "version": "0.162.0", "service": "ai-fastapi-course", "source": source, "env": settings.app_env}

@router.get("/error")
async def error_demo():
    raise HTTPException(status_code=400, detail="这是一个错误示例")


@router.get("/system-error-demo")
async def system_error_demo():
    result = 1 / 0
    return {
        "result": result
    }


@router.get("/health/redis")
async def redis_health(
    redis: Redis = Depends(get_redis_client),
):
    pong = await redis.ping()

    return {
        "status": "ok" if pong else "error",
        "redis": pong,
    }