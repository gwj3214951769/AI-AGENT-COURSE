from typing import Any, TypeVar, Generic

from pydantic import BaseModel, Field


T = TypeVar("T") # 泛型
# Generic[T]：声明这是泛型类，参数为T  并可以写成ApiResponse[User]
class ApiResponse(BaseModel, Generic[T]): 
    code: int = Field(default=200, description="业务状态码")
    message: str = Field(default="success", description="提示消息")
    data: T | None = Field(default=None, description="返回数据")
    trace_id: str | None = Field(default=None, description="请求追踪ID")

class ErrorDetail(BaseModel):
    field: str | None = Field(default=None, description="错误字段名")
    message: str = Field(..., description="错误消息")
    
class ErrorResponse(BaseModel):
    code: int = Field(default=500, description="错误码")
    message: str = Field(default="error", description="错误消息")
    data: dict | list | None = Field(default=None, description="错误详情")
    trace_id: str | None = Field(default=None, description="请求追踪ID")