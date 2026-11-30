from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.user import User


class UserRepository:
    """用户数据访问层。不抛业务异常，只做数据操作。"""

    async def create_user(
        self,
        db: AsyncSession,
        id: str,
        username: str,
        role: str = "user",
        is_active: bool = True,
    ) -> User:
        user = User(
            id=id,
            username=username,
            role=role,
            is_active=is_active,
        )
        db.add(user)
        await db.commit()    
        await db.refresh(user) 
        return user

    async def get_user_by_id(
        self,
        db: AsyncSession,
        user_id: str,
    ) -> User | None:
        stmt = select(User).where(User.id == user_id)
        result = await db.execute(stmt)
        return result.scalar_one_or_none()


# 单例，方便直接 import 使用
user_repository = UserRepository()  