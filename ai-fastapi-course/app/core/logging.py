import logging
import sys

from app.core.request_context import get_trace_id, get_user_id

class RequestContextFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        record.trace_id = get_trace_id()
        record.user_id = get_user_id()
        return True
    
# setup_logging() = 配置 root logger：输出到控制台、统一格式、每条日志自动带 trace_id 和 user_id，是整个应用可观测性（日志追踪）的初始化入口
def setup_logging() -> None:
    # Python 的日志是树形结构，所有子 logger（logging.getLogger("app.xxx")）默认向上冒泡到 root，所以配置 root 就能统一管所有日志。
    logger = logging.getLogger() # 不传名字 → 拿到根 logger（root logger）
    
    logger.setLevel(logging.INFO) #只输出 INFO 及以上级别（INFO/WARNING/ERROR/CRITICAL），DEBUG 被过滤掉。
    
    # 目的：防止重复输出。如果 setup_logging() 被调用两次（比如 uvicorn reload、测试里多次 import），不清空会出现每条日志打印多遍。
    logger.handlers.clear()  # 移除 root logger 上之前挂的所有 handler
    
    # StreamHandler 把日志写到流，这里指定 sys.stdout（标准输出）。
    #选 stdout 而不是默认的 stderr，是为了让容器/Docker/K8s 的日志采集更规范（stdout 常被统一收集）。
    handler = logging.StreamHandler(sys.stdout)
    
    # 定义日志格式
    formatter = logging.Formatter(
        fmt=(
            "%(asctime)s | %(levelname)s | "
            "trace_id=%(trace_id)s | user_id=%(user_id)s | "
            "%(name)s:%(lineno)d | %(message)s" 
        ),
        datefmt="%Y-%m-%d %H:%M:%S",    # 控制 %(asctime)s 输出成什么格式。底层用 time.strftime() 的格式串。
    )
    #把格式挂到 handler 让这个 handler 用上面定义的格式输出
    handler.setFormatter(formatter)
    
    # 在每条日志 record 被处理前，动态把当前请求的 trace_id / user_id 写进 record，这样第 5 步的 %(trace_id)s 才有值
    handler.addFilter(RequestContextFilter())
    
    # 真正让配置生效：root logger 有了输出目标 + 格式 + 过滤器，之后任何 logger.info(...) 都会按这个规则输出。
    logger.addHandler(handler)


# 同名返回同一个对象（logging 内部有字典缓存）。所以 get_logger("app.api") 调多次拿到的是同一个 logger，可放心在模块顶部调一次。
#不传 name（logging.getLogger()）→ 返回 root logger；传 name → 返回对应子 logger。
#子 logger 默认继承父级（最终 root）的 level、handler、filter，并向上冒泡（propagate）。所以你在 setup_logging() 里配好 root，这里 get_logger(__name__) 就能自动用上统一格式和 trace_id 注入。
def get_logger(name: str) -> logging.Logger:
    return logging.getLogger(name)

"""
sys.stdin	输入	读用户输入	 文件描述符为0        
sys.stdout	输出	正常程序输出（print 默认走这）	文件描述符为1
sys.stderr	错误	错误、警告、诊断日志	文件描述符为2


formatter = logging.Formatter(
    fmt=...,
    datefmt="%Y-%m-%d %H:%M:%S",
    defaults={"trace_id": "-", "user_id": "-"},   # 缺失时用默认值（3.10+）
)

defaults 的查找顺序：先查 record.__dict__，没有再查 defaults。所以 filter 塞了就用真实值，没塞就用 -。

%(xxx)s 从 LogRecord 属性取值：asctime/levelname/name/lineno/message 是 logging 自带；trace_id/user_id 是 filter 在 filter(record) 里动态塞进 record 的（源头是 ContextVar）。没塞又没 defaults 兜底就 KeyError。

业务代码里用 logging.getLogger(__name__)（如 app.services.chat），它没有自己的 handler，但 propagate=True（默认），会一路冒泡到 app，用 app 的 handler 输出——这就是"子 logger 共享父 handler"的设计。
root
 └── app                    ← getLogger("app")
      └── app.services      ← getLogger("app.services")
           └── app.services.chat   ← getLogger("app.services.chat")
"""