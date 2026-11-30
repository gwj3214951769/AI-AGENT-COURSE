from contextvars import ContextVar

# 在异步并发中安全地"传递请求上下文"
# 异步并发安全的"隐式全局变量"：每个请求 task 一份独立副本，跨层共享 trace_id / user_id，让日志能串联、权限能校验，且不会像全局变量那样并发串号。
# trace_id_var: ContextVar[str] = ContextVar("trace_id", default="-")
trace_id_var: ContextVar[str] = ContextVar("trace_id")  
user_id_var: ContextVar[str] = ContextVar("user_id")

def set_trace_id(trace_id: str) -> None:
    """
    返回一个 Token，记录"set 之前的值"，用于之后 reset() 还原。
    """
    trace_id_var.set(trace_id)  
    
def set_user_id(user_id: str) -> None:
    user_id_var.set(user_id)
    

def get_trace_id() -> str:
    """
    当前 task 里 set 过 → 返回该值
    没 set 过 → 返回 default（没 default 则抛 LookupError）
    """
    return user_id_var.get()


def get_user_id() -> str:
        return user_id_var.get()
    
