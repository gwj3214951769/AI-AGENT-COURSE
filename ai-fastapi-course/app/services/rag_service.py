import uuid 
import json
from app.schemas.chat import SourceDocument, TokenUsage
from app.schemas.rag import RAGQueryRequest, RAGQueryResponse
from app.repositories.knowledge_repository import knowledge_repository

from app.core.exceptions import AppException, ErrorCode
from app.core.logging import get_logger
from redis.asyncio import Redis
from app.redis.cache import (
    cache_rag_result,
    get_cached_rag_result,
)

logger = get_logger(__name__)

async def query_rag(request: RAGQueryRequest, redis: Redis | None = None) -> RAGQueryRequest:
    if redis:
        result = await get_cached_rag_result(
            redis=redis,
            question_hash=request.question,
            knowledge_base_id=request.knowledge_base_id
        )   

        if result:
            logger.info("cached_rag_result_hit")
            loads_result = json.loads(result)
            return RAGQueryResponse(
                answer=loads_result["answer"],
                knowledge_base_id=request.knowledge_base_id,
                sources=loads_result["sources"],
                usage=TokenUsage(
                    prompt_tokens=len(request.question),
                    completion_tokens=len(answer),
                    total_tokens=len(request.question) + len(answer),
                ),
                trace_id=f"trace_{uuid.uuid4().hex[:8]}",
            )

    logger.info(f"rag_query_start knowledge_base_id={request.knowledge_base_id} tok_k={request.top_k}")
    if request.knowledge_base_id == "kb_error":
        raise AppException(
            message="知识库查询失败",
            code=ErrorCode.RAG_QUERY_FAILED,
            status_code=500,
            data={
                "knowledge_base_id": request.knowledge_base_id
            },
        )
    sources = await knowledge_repository.search_documents(
        question=request.question,
        knowledge_base_id=request.knowledge_base_id,
        top_k=request.top_k,
        metadata_filter=request.metadata_filter,
    )
    
    answer = f"根据知识库{request.knowledge_base_id}的内容，RAG是检索增强生成。"
    
    if redis:
        await cache_rag_result(
            redis=redis,
            question_has=request.question,
            knowledge_base_id=request.knowledge_base_id,
            answer=answer,
            sources=sources
        )
        
    logger.info(f"rag_query_success knowledge_base_id={request.knowledge_base_id} source_count={len(answer)}")
    return RAGQueryResponse(
        answer=answer,
        knowledge_base_id=request.knowledge_base_id,
        sources=sources,
        usage=TokenUsage(
            prompt_tokens=len(request.question),
            completion_tokens=len(answer),
            total_tokens=len(request.question) + len(answer),
        ),
        trace_id=f"trace_{uuid.uuid4().hex[:8]}",
    )