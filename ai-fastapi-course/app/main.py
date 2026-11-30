from fastapi import FastAPI, Query
from app.schemas.chat import ChatRequest, ChatResponse
from app.services.chat_service import chat_with_ai

# from app.api.v1.health import router as health_router
# from app.api.v1.chat import router as chat_router
# from app.api.v1.conversation import router as conversation_router
# from app.api.v1.rag import router as rag_router

from app.api.v1.api import api_router as chat_router
from app.core.config import settings
from app.core.exception_handlers import register_exception_handlers
from app.core.logging import setup_logging
from app.core.middleware import register_middleware

from contextlib import asynccontextmanager
from app.redis.client import close_redis

from fastapi.middleware.cors import CORSMiddleware

# print(settings.app_name)

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield
    await close_redis()
    

def create_app() -> FastAPI:
    # 初始化日志配置
    setup_logging()
    
    app = FastAPI(
        title=settings.app_name,
        description="Python + FastAPI + LLM + Agent 开发实战",
        version=settings.app_version,
        debug=settings.debug,
        lifespan=lifespan,
    )
    
    app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",   # Vite 开发服务器默认端口（Vue/React）
        "http://127.0.0.1:5173",  
        "http://localhost:3000",   # Create React App / Next.js 默认端口
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5500",
        "null",    # file:// 协议打开的页面（如双击本地 HTML）发送的 Origin 就是字符串 "null"

    ],
    allow_credentials=True,   # 浏览器会把 credentials: include 的请求带上 Cookie
    allow_methods=["*"],     # GET/POST/PUT/DELETE... 全放行
    allow_headers=["*"],    # 前端可发任意自定义头（如 x-api-key、x-user-id
) 
    
    # 注册中间件
    register_middleware(app)
    register_exception_handlers(app)
    app.include_router(chat_router, prefix=settings.api_v1_prefix)
    # app.include_router(chat_router, prefix=settings.api_v1_prefix, tags=["chat"])
    # app.include_router(health_router, prefix=settings.api_v1_prefix, tags=["health"])
    # app.include_router(conversation_router, prefix=settings.api_v1_prefix, tags=["conversations"])
    # app.include_router(rag_router, prefix=settings.api_v1_prefix, tags=["rag"])
    

    @app.get("/")
    async def root():
        return {
            "message": settings.app_name,
            "version": settings.app_version, 
            "env": settings.app_env
        }

    @app.get("/users/{user_id}")
    async def get_user(user_id: int):
        return {
            "id": user_id,
            "name": f"User {user_id}"
        }

    @app.get("/search")
    async def search(
        q: str = Query(..., min_length=1, max_length=100, description="Query String"), 
        page: int = Query(default=1, ge=1, description="Page number"), 
        size: int = Query(default=10, ge=1, le=100, description="Page size")
    ):
        return {
            "q": q,
            "page": page,
            "size": size
        }
    
    return app
    

app = create_app()
