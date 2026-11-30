from fastapi import APIRouter, Path, Query, Body, Depends, Request
from app.schemas.response import ApiResponse
from app.schemas.chat import ChatResponse, ChatRequest, GenerateTitleRequest, GenerateTitleResponse
from app.services.chat_service import chat_with_ai
from app.dependencies.auth import get_current_user
from app.dependencies.llm import get_llm_provider
from app.schemas.user import CurrentUser
from app.core.request_context import get_trace_id
from sqlalchemy.ext.asyncio import AsyncSession
from app.dependencies.database import get_db_session
from redis.asyncio import Redis
from app.dependencies.redis import get_redis_client
from app.dependencies.rate_limit import chat_rate_limit
from app.llm.base import BaseLLMProvider
from app.dependencies.llm import get_llm_provider

from fastapi.responses import StreamingResponse
from app.services.chat_stream_service import stream_chat_with_ai

router = APIRouter()

# response_model=ChatResponse  ( -> ChatResponse )
@router.post("/chat", response_model=ApiResponse[ChatResponse], dependencies=[Depends(chat_rate_limit)])
async def chat(
    request: ChatRequest,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db_session),
    redis: Redis = Depends(get_redis_client),
    llm_provider: BaseLLMProvider = Depends(get_llm_provider),
) -> ApiResponse[ChatResponse]:
    request.user_id = current_user.user_id
    
    result = await chat_with_ai(
        request=request,
        db=db,
        redis=redis,
        llm_provider=llm_provider,
    )

    result.trace_id = f"{result.trace_id}_user_{current_user.user_id}"

    return ApiResponse[ChatResponse](
        data=result
    )
    
@router.post(
    "/chat/stream",
    dependencies=[Depends(chat_rate_limit)],
)
async def chat_stream(
    request_body: ChatRequest,
    request: Request,
    current_user: CurrentUser = Depends(get_current_user),
    db: AsyncSession = Depends(get_db_session),
    redis: Redis = Depends(get_redis_client),
    llm_provider: BaseLLMProvider = Depends(get_llm_provider),
):
    request_body.user_id = current_user.user_id
    request_body.stream = True
    
    async def event_generator():
        async for event in stream_chat_with_ai(
            request=request_body,
            llm_provider=llm_provider,
            db=db,
            redis=redis,
        ):
            if await request.is_disconnected():  # 检测客户端是否已断开连接
                break
            
            yield event

    return StreamingResponse(
        event_generator(),   # 异步生成器（或普通生成器）
        media_type="text/event-stream",   # SSE 的标准 MIME 类型。浏览器 EventSource 靠它识别这是事件流
        headers={
            "Cache-Control": "no-cache",  # 禁止浏览器/代理缓存流式响应（SSE 本身也不该被缓存）
            "Connection": "keep-alive",  # 保持长连接不断开。HTTP/1.1 默认就是 keep-alive，但显式声明更稳（HTTP/2 下此头会被忽略，无害）
            "X-Accel-Buffering": "no",  # Nginx 专用：禁用 Nginx 的响应缓冲（proxy_buffering）。不加这行，Nginx 会把流攒满 buffer 才发，导致 SSE "卡住不实时"。
        },  
    )


#--------------------------------------
@router.post("/conversations/{conversation_id}/chat}", response_model=ApiResponse[ChatResponse])
async def chat_in_conversation(
    request: ChatRequest,
    conversation_id: str = Path(..., description="会话ID"),
    debug: bool = Query(default=False, description="是否开启调试模式")
) -> ApiResponse[ChatResponse]:
    res = await chat_with_ai(request)
    if debug:   
        res.trace_id = res.trace_id or "debug_trace"
        # print(f"debug info: {res}")   
    res.session_id = conversation_id
    return ApiResponse[ChatResponse](
        data=res
    )
    
# 多个 Body 参数时，embed 自动为 True   (请求体必须是一个带键的对象)
# @router.post("/title") 
# async def title(message: str = Body(..., embed=True, min_length=1, description="消息内容")):
#     return{
#         "title": message[:20]
#     }


@router.post("/title", response_model=ApiResponse[GenerateTitleRequest]) 
async def title(request: GenerateTitleRequest) -> ApiResponse[GenerateTitleResponse]:
    title = request.title[:20]
    return ApiResponse[GenerateTitleResponse](
        data=GenerateTitleResponse(title=title)
    )

@router.post("/chat/di-demo")
async def chat_di_demo(
        request: ChatRequest,
        current_user: CurrentUser = Depends(get_current_user),
        llm_provider: MockLLMProvider = Depends(get_llm_provider)
) -> ApiResponse[ChatResponse]:
    latest_message = request.messages[-1].content
    
    answer = await llm_provider.chat(
        message=f"用户 {current_user.username} 问：{latest_message}"
    )
    
    result = ChatResponse(
        answer=answer,
        model=llm_provider.model,
        session_id=request.session_id,
    )
    
    return ApiResponse[ChatResponse](
        data=result,
        trace_id=get_trace_id(),
    )