from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from app.core.config import settings

# 异步数据库引擎
engine = create_async_engine(
    settings.database_url,
    echo=settings.debug,    # 如果 debug 是 true，会打印 SQL。
    pool_pre_ping=True,  # 表示连接池使用连接前先检查连接是否可用
)

# 异步 Session 工厂
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,   # True（默认）：commit 后对象属性全部作废，下次访问任意属性会自动去 DB 重新查一遍。False：commit 后对象保持原样，属性还是内存里那份值，不会触发查询。
)