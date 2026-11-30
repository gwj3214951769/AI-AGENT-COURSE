from app.db.base import Base
from app.db.session import engine

# 必须导入 models，确保 metadata 里能收集到表
# from app import models  # noqa: F401
from app.models import *


async def init_db():
    # begin() 语义：进入时开启事务，退出时自动 COMMIT；若抛异常则自动 ROLLBACK。
    async with engine.begin() as conn:   # 从异步引擎获取一个连接，并开启事务
        await conn.run_sync(Base.metadata.create_all)  # create_all 只建 Base.metadata 里的表