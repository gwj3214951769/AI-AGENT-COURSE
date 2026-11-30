# scripts/recreate_tables.py
import asyncio

from app.db.base import Base
from app.db.session import engine
from app.models import Conversation, Message, User  # noqa: F401  确保全部注册


async def recreate():
    async with engine.begin() as conn:
        # # 会删除所有表及数据，仅限开发环境
        # await conn.run_sync(Base.metadata.drop_all)
        # await conn.run_sync(Base.metadata.create_all)
        await conn.run_sync(Message.__table__.drop, checkfirst=True) # checkfirst=True表不存在时不会报错，适合反复运行的开发脚本
        await conn.run_sync(Message.__table__.create)
    #     create_all创建单个表   
    #     await conn.run_sync(
    #     Base.metadata.create_all,
    #     tables=[Message.__table__],
    # )
    await engine.dispose()  # # 释放连接池
    print("message 表已删除并重建")
    # print("所有表已删除并重建")


if __name__ == "__main__":
    asyncio.run(recreate())