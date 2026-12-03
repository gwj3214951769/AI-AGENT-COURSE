from app.db.base import Base
from app.db.session import engine

# # noqa: F401 是告诉 linter（代码检查工具）："我知道这个 import 没用名字，但我要它的副作用，别报警。"
# 必须导入 models，确保 metadata 里能收集到表
# 注册不是"做完的事"，而是 import 的产物；不 import，注册根本没发生。
# 定义模型 = 写了注册代码；import 模型 = 真正执行注册代码
# class User(Base) 是"定义注册动作"，import models 才是"执行它"。
# metadata 是运行时收集的。如果你的模型写在 models.py 里，但主程序从没 import 过它，那些类根本没被定义，Base.metadata 就是空的——create_all 什么都不建，也不报错。
# from app import models  # noqa: F401
from app.models import *


async def init_db():
    # begin() 语义：进入时开启事务，退出时自动 COMMIT；若抛异常则自动 ROLLBACK。
    async with engine.begin() as conn:   # 从异步引擎获取一个连接，并开启事务
        await conn.run_sync(Base.metadata.create_all)  # create_all 只建 Base.metadata 里的表