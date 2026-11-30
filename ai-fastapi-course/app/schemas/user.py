from enum import Enum
from pydantic import BaseModel, Field

class UserRole(str, Enum):
    ADMIN = "admin"
    USER = "user"
    GUEST = "guest"
    

class CurrentUser(BaseModel):
    user_id: str = Field(..., description="")
    username: str = Field(..., description="")
    role: UserRole = Field(default=UserRole.USER, description="")
    is_active: bool = Field(default=True, alias="isActive", description="")