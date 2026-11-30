from datetime import datetime

from sqlalchemy import DateTime, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class Conversation(Base):
    __tablename__ = "conversations"

    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    user_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    status: Mapped[str] = mapped_column(String(50), nullable=False, default="active")

    created_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime,
        default=datetime.now,
        nullable=False,
    )

    messages = relationship(
        "Message",                      # 关联的目标模型
        back_populates="conversation",  # 双向关系的对应属性
        # "all" = save-update, merge, refresh-expire, expunge, delete
        # delete-orphan	子从父集合中被移除（成为孤儿）时，子也 delete
        cascade="all, delete-orphan",   # 级联行为
    )
    
    """
    这行是 SQLAlchemy 关系上的级联策略，控制"对父对象（Conversation）做操作时，要不要连带处理子对象（Message）"。
    拆开看是两部分：
    all —— 一个打包值，等价于同时开启：
    单项 	含义 
    save-update	把子对象加进父对象列表时，自动把它加入 session（默认就有）
    merge	session.merge() 父对象时，子对象也一起 merge
    refresh-expire	刷新父对象时，子对象缓存也失效
    expunge	父对象从 session 移除时，子对象也一起移除
    delete	删除父对象时，子对象也一起从数据库删除
    delete-orphan —— "孤儿删除"：
    当一条 Message 从 conversation.messages 列表中被移除，或它的 conversation 被置空，它就变成了"孤儿"
    SQLAlchemy 会直接对这个孤儿执行 DELETE，而不是留着它在数据库里
    """