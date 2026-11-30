import time
import uuid

from fastapi import FastAPI, Request
from starlette.responses import Response

from app.core.logging import get_logger
from app.core.request_context import set_trace_id, set_user_id


logger = get_logger(__name__)

# "http" 表示只处理 HTTP 请求（WebSocket 另有 "websocket"）。
# 装饰的函数签名必须是 (request, call_next)，返回 Response。
# 等价于 app.add_middleware(BaseHTTPMiddleware, dispatch=你的函数)
def register_middleware(app: FastAPI):
    @app.middleware("http")
    async def trace_and_log_middleware(request: Request, call_next):
        start_time = time.perf_counter()  # 测量时间间隔（耗时）的高精度单调时钟，专门用来测代码跑多久。

        trace_id = request.headers.get("x-trace-id") or f"trace_{uuid.uuid4().hex[:12]}"
        user_id = request.headers.get("x-user-id") or "-"

        set_trace_id(trace_id)
        set_user_id(user_id)

        logger.info(
            f"request_start method={request.method} path={request.url.path}"
        )

        try:
            # await call_next(request)：执行后续整条链路（后面的中间件 → 路由 → service → DB），拿到最终返回的 Response 对象。
            # 实际返回类型是 Starlette Response 的子类
            response: Response = await call_next(request)
        except Exception:
            cost_ms = (time.perf_counter() - start_time) * 1000
            logger.exception(
                f"request_exception method={request.method} "
                f"path={request.url.path} cost_ms={cost_ms:.2f}"
            )
            raise

        cost_ms = (time.perf_counter() - start_time) * 1000

        response.headers["x-trace-id"] = trace_id
        response.headers["x-process-time-ms"] = f"{cost_ms:.2f}"

        logger.info(
            f"request_end method={request.method} "
            f"path={request.url.path} status_code={response.status_code} "
            f"cost_ms={cost_ms:.2f}"
        )

        return response
    
"""
time.perf_counter():
单调递增	永远往前走，不会被系统时间调整（NTP、用户改时钟）影响倒退
精度最高	平台能提供的最高分辨率（通常纳秒级，Windows 上也有微秒级）
无意义绝对值	起点是"某个不确定的时刻"，不能当"现在几点"用
返回 float 秒	已含小数部分，elapsed * 1000 转毫秒
"""