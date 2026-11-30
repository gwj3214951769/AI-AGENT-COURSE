from fastapi import Header, HTTPException, status, Depends
from app.schemas.user import CurrentUser, UserRole
from app.core.config import settings
from app.core.request_context import set_user_id

async def verfy_api_key(
    x_api_key: str | None = Header(default=None),
    
) -> str:
    if not x_api_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing API key")
    if x_api_key != settings.app_api_key:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDED, detail="Invalid API key")
    return x_api_key

async def get_current_user(
    # FastAPI 有依赖缓存，同一个依赖在同一请求内只执行一次。
    api_key: str = Depends(verfy_api_key, use_cache=True), # use_cache=False 每次请求都重新验证 
    x_user_id: str | None = Header(default=None, alias="X-User-Id"), 
    x_username: str | None = Header(default=None, alias="x-username"),
    x_user_role: str | None = Header(default="user")
) -> CurrentUser:
    if not x_user_id:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, default="Missing x_user_id")
        
    if not x_username:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, default="Missing username")
    
    # if x_user_id is None or x_username is None:
    #     raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, default="Missing user ID or username")
    role = UserRole.ADMIN if x_user_role == "admin" else UserRole.USER
    set_user_id(x_user_id)
    return CurrentUser(user_id=x_user_id, username=x_username, role=role, is_active=True)



async def require_admin(
    current_user: CurrentUser = Depends(get_current_user)    
) -> CurrentUser:
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Not enough permissions")
    return current_user



async def require_active_user(
    current_user: CurrentUser = Depends(get_current_user),
) -> CurrentUser:
    if not current_user.is_active:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="用户已被禁用",
        )

    return current_user