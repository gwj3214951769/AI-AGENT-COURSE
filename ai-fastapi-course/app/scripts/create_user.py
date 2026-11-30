import asyncio

from app.db.session import AsyncSessionLocal   # 按你实际 session 工厂名调整
from app.repositories.user_repository import user_repository


async def main() -> None:
    async with AsyncSessionLocal() as db:
        try:
            # 先查，避免重复创建时主键冲突
            existing = await user_repository.get_user_by_id(db, "u_10001")
            if existing:
                print(f"用户已存在：{existing.id} / {existing.username}")
                return

            user = await user_repository.create_user(
                db,
                id="u_10001",
                username="dawei",
                role="user",
                is_active=True,
            )
            print(f"创建成功：id={user.id}, username={user.username}, role={user.role}, is_active={user.is_active}")
        except Exception:
            await db.rollback() # 撤销当前事务里所有未提交的改动，把数据库恢复到事务开始前的状态
            raise  # 原样抛出当前异常，保留原始 traceback


if __name__ == "__main__":
    asyncio.run(main())