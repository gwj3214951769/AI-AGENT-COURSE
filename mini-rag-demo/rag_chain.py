import os

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

from retriever import build_retriever

"""
load_dotenv(
    dotenv_path=".env.local",  # 指定文件路径，默认是 .env
    override=True,             # 是否覆盖已存在的环境变量，默认 False
    verbose=True,              # 打印调试信息
    encoding="utf-8",          # 文件编码
)
"""
load_dotenv()   


def build_rag_chain():
    # 1. 创建 Chat Model
    llm = ChatOpenAI(
        model=os.getenv(
            "CHAT_MODEL",
            "deepseek-chat",
        ),
        api_key=os.getenv(
            "DEEPSEEK_API_KEY",
        ),
        base_url=os.getenv(
            "DEEPSEEK_BASE_URL",
            "https://api.deepseek.com",
        ),
        temperature=0,
    )

    # 2. 创建 Retriever
    retriever = build_retriever()

    # 3. 定义 Prompt
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                """
你是企业内部知识库助手。

请严格根据提供的上下文回答问题。

如果上下文没有相关信息，请明确回答：
“知识库中没有找到相关信息。”

不要编造企业制度、业务规则或数据。

上下文：
{context}
""",
            ),
            (
                "human",
                "{question}",
            ),
        ]
    )

    # 4. 构建 RAG 执行函数
    def invoke(question: str):
        # 检索文档
        documents = retriever.invoke(
            question
        )

        # 构建 Context
        context = "\n\n".join(
            document.page_content
            for document in documents
        )

        # 构建 Prompt
        messages = prompt.format_messages(
            question=question,
            context=context,
        )

        # 调用 LLM
        response = llm.invoke(
            messages
        )

        return {
            "question": question,
            "answer": response.content,
            "context": context,
            "documents": documents,
        }

    return invoke