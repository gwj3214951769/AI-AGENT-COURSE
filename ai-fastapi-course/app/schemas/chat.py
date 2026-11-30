from pydantic import BaseModel, Field, field_validator, ConfigDict
from enum import Enum
from typing import Any


class GenerateTitleRequest(BaseModel):
    title: str = Field(..., min_length=1, max_length=500, description="标题内容")
    
class GenerateTitleResponse(BaseModel):
    title: str = Field(..., min_length=1, max_length=500, description="生成的标题")


class MessageRole(str, Enum):
    SYSTEM = "system"  # 系统提示词 用来定义AI的身份和规则
    USER = "user"  # 用户输入
    ASSISTANT = "assistant"  # AI的回复
    TOOL = "tool"  # 工具调用
    
class ChatMessage(BaseModel):
    role: MessageRole = Field(..., description="消息角色")
    content: str = Field(..., min_length=1, max_length=500, description="消息内容")

class TokenUsage(BaseModel):
    prompt_tokens: int = Field(default=0, ge=0, description="输入 token 数")  
    completion_tokens: int = Field(default=0, ge=0, description="输出 token 数")  
    total_tokens: int = Field(default=0, ge=0,description="总 token 数")
    
class SourceDocument(BaseModel):
    document_id: str = Field(..., min_length=1, max_length=500, description="文档 ID")
    title: str = Field(..., description="文档标题")
    content: str = Field(..., min_length=1, max_length=500, description="命中的文档片段")
    score: float = Field(0.0, ge=0, le=1, description="相关性分数")    
    metadata: dict[str, Any] = Field({}, description="文档元数据")
     
        
class ChatRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    messages: list[ChatMessage] = Field(..., min_length=1, description="对话消息列表")
    
    model: str = Field("gpt-3.5-turbo", description="模型名称")
    temperature : float = Field(0.5, description="模型温度")
    stream: bool = Field(False, description="是否流式输出")
    session_id: str | None = Field(None, description="会话 ID")
    user_id: str | None = Field(None, description="用户 ID")
    
    prompt_scenario: str | None = Field(
        default=None,
        description="Prompt 场景，如 general_chat / ecommerce_customer_service / rag_qa",
    )   
    prompt_version: str | None = Field(
        default="v1",
        description="Prompt 版本",
    )
    metadata: dict[str, Any] = Field(default_factory=dict, description="扩展的元数据")
    
    
    @field_validator("model")
    @classmethod
    def validate_model(cls, value: str) -> str:
        supported_models = [
            "deepseek-chat",
            "qwen-plus",
            "gpt-4o-mini",
            "gpt-4.1-mini",
        ]

        if value not in supported_models:
            raise ValueError(f"不支持的模型：{value}")

        return value
        
    

class ChatResponse(BaseModel):
    answer: str = Field(..., description="AI 回答")
    model: str = Field(..., description="模型名称")
    # 前端继续追问的时候要带上之前的对话上下文
    session_id: str | None = Field(None, description="会话 ID")
    # 用户消息反馈 点赞 点踩
    message_id: str | None = Field(None, description="消息 ID")
    # 模型调用详情 比如用了多少Token
    usage: TokenUsage | None = Field(default_factory=TokenUsage, description="Token 用量")
    # RAG 引用来源
    sources: list[SourceDocument] = Field(default_factory=list, description="引用来源")
    # 链路追踪ID　日志追踪ID
    trace_id: str | None = Field(None, description="链路追踪 ID")
    metadata: dict[str, Any] = Field(default_factory=dict, description="扩展信息")

