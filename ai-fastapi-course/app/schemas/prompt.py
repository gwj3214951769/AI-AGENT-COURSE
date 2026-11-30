from typing import Literal

from pydantic import BaseModel, Field

# Literal 类型（PEP 586），用于表示"值必须是某几个字面量之一"，是类型注解里表达"枚举式取值"的轻量方式
class IntentClassificationResult(BaseModel):
    intent: Literal[
        "query_order",
        "refund",
        "product_question",
        "other",
    ] = Field(..., description="用户意图")
    
    confidence: float = Field(..., ge=0, le=1, description="置信度")