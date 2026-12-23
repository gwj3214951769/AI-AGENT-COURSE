# Research Notes

研究主题：Deep Research Agent 架构设计

## 关键发现
- AI Agent 平台正在从单点 Chatbot 走向企业级可编排平台。
- Deep Research 类任务需要 Planning、Sub-Agent、Workspace 和 Context 管理。
- 企业落地重点不是模型本身，而是权限、数据、工具、安全、评估和可观测性。
- RAG 可以为 DeepAgent 提供企业内部知识，Sub-Agent 可以隔离复杂研究上下文。

## Sources

### AI Agent 平台趋势
- type：web
- score：0.9
- url：https://example.com/0
- file_path：

查询：Deep Research Agent 架构设计
AI Agent 平台正在从单点 Chatbot 走向可编排、可观测、可评估的企业级 Agent 平台。

### Deep Research 场景
- type：web
- score：0.85
- url：https://example.com/1
- file_path：

查询：Deep Research Agent 架构设计
Deep Research 类任务通常需要规划、资料检索、分析、写作、审查和来源追踪。

### 企业知识库 RAG 架构
- type：enterprise_kb
- score：0.95
- url：
- file_path：/kb/0.md

查询：Deep Research Agent 架构设计
企业知识库包含文档解析、Chunk、Embedding、Vector Store、高级 Retrieval 和 Evaluation。

### DeepAgents 内部规范
- type：enterprise_kb
- score：0.9099999999999999
- url：
- file_path：/kb/1.md

查询：Deep Research Agent 架构设计
复杂任务应先 Planning，再通过 Sub-Agent 分工，长内容写入 Workspace。