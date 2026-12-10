uv init
uv venv

当你运行 uv init 时，它主要会生成项目的基本文件，例如 pyproject.toml、README.md 等，为项目搭建好骨架。
虚拟环境 (.venv) 和锁文件 (uv.lock) 被设计为在首次需要时才创建。具体来说，当你第一次执行以下任一“项目命令”时，uv 才会在项目根目录下创建虚拟环境：

uv run：用于运行项目中的命令或脚本。

uv sync：用于同步项目的依赖环境。

uv lock：用于解析并锁定依赖版本。

uv add <package>：用于添加新的依赖包。

这种“按需创建”的机制是 uv 速度快的原因之一，它避免了在仅仅初始化项目时就进行不必要的文件操作。

.venv\Scripts\Activate.ps1
python --version
uv --version
uv add fastapi
uv add "uvicorn[standard]"
uv pip list

uv run uvicorn app.main:app --reload  /  uvicorn app.main:app --reload


uvicorn app.main:app --reload

uvicorn == 启动服务器
app.main = python 模块路径
:app = main.py 中的 app 实例
--reload = 自动重载代码更改


frontend-demo/ai-chat-demo.html
启动一个静态服务器
python -m http.server 5173
http://127.0.0.1:5173/frontend-demo/ai-chat-demo.html



api==接口层  --- 接收请求 读取参数 校验参数 调用业务逻辑层
schemas==数据模型层 ，请求和响应模型 ：参数校验  Swagger 文档
services==业务逻辑层： 调用LLM 调用向量数据库 调用外部服务 Agent 组合repositories
repostories==数据访问层：数据库操作 文件系统操作 redis
-------- db  redis llm tool vector db
models==数据模型
core==核心配置 日志 异常 常量  安全 初始化配置
denpendencies==依赖注入  fastapi 依靠



main.py ---  api/v1/api.py -
    chat.py  会话相关的接口
    health.py  健康检查接口
    conversation.py  会话管理接口
    rag.py    检索增强生成接口

pgsql 向量数据库
    pgvector
milvus
qdrant
elaticsearch



## 日志与异常处理

本项目统一使用：

```text
Middleware
+
Exception Handler
+
Logger
+
trace_id

40000 请求错误
40100 未认证
40300 无权限
40400 资源不存在
42200 参数校验失败
50001 模型不支持
50002 LLM 调用失败
50003 RAG 查询失败
50004 Tool 调用失败
50005 Agent 执行失败
50000 服务器内部错误


---

# 三十七、34｜当前完整请求链路

## 【实操】

```text id="ye5h2t"
HTTP Request
    ↓
trace_and_log_middleware
    ↓
生成 trace_id
    ↓
记录 request_start
    ↓
verify_api_key
    ↓
get_current_user
    ↓
Router
    ↓
Service
    ↓
Repository / LLM / RAG
    ↓
如果成功：ApiResponse
    ↓
如果失败：Exception Handler -> ErrorResponse
    ↓
Middleware 添加响应头
    ↓
记录 request_end
    ↓
HTTP Response
-------------------------------
uv add sqlalchemy asyncpg                                                     
uv add greenlet 

uv run python -m app.scripts.create_tables    

uv add alembic

alembic init -t async alembic
初始化 Alembic
使用 async 模板
目录名叫 alembic
-----------------------------------------------
REDIS_URL=redis://:redis123@localhost:6379/0
edis 默认有多个逻辑数据库，编号从 0 开始。
docker compose exec redis redis-cli
SCAN 0 MATCH chat:* COUNT 100

redis://
= Redis 协议

:redis123
= 密码

localhost
= 主机

6379
= 端口

/0
= Redis database index
--------------------------------------
安装 redis-py
uv add redis

client.py
= 创建 Redis 客户端

keys.py
= 统一管理 key 命名

cache.py
= 缓存封装

rate_limit.py
= 限流

lock.py
= 分布式锁

agent_state.py
= Agent 状态缓存


uv add httpx




HTTP Request
 ↓
Middleware trace_id
 ↓
verify_api_key
 ↓
rate_limit
 ↓
get_current_user
 ↓
get_db_session
 ↓
get_redis_client
 ↓
Chat Router
 ↓
ChatService
 ↓
LLMProvider.chat()
 ↓
DeepSeek / Qwen / OpenAI API
 ↓
LLMResponse
 ↓
保存 Message + Usage
 ↓
返回 ChatResponse