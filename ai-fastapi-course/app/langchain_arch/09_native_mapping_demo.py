"""
f"{s:<30}"   # 左对齐，右补空格（默认填充）
f"{s:>30}"   # 右对齐，左补空格
f"{s:^30}"   # 居中
f"{s:*<30}"  # 左对齐，用 * 填充 → "abc***************************"
f"{s:0>30}"  # 右对齐，用 0 填充（数字补零常用）
"""


NATIVE_TO_LANGCHAIN_MAPPING = {
    "LLMMessage": "SystemMessage / HumanMessage / AIMessage / ToolMessage",
    "BaseLLMProvider": "ChatModel",
    "PromptService": "ChatPromptTemplate",
    "StructuredOutputService": "OutputParser",
    "ToolDefinition": "Tool / StructuredTool",
    "ToolRegistry": "tools list / 自建 Registry",
    "ToolExecutor": "Agent 工具执行 + 自建权限控制",
    "ChatService": "Chain / Runnable 编排",
    "ToolCallingService": "Agent",
    "RAGService": "Retriever + RAG Chain",
}


def main():
    for native, langchain in NATIVE_TO_LANGCHAIN_MAPPING.items():
        print(f"{native:<30} -> {langchain}")


if __name__ == "__main__":
    main()


"""
LLMMessage                     -> SystemMessage / HumanMessage / AIMessage / ToolMessage
BaseLLMProvider                -> ChatModel
PromptService                  -> ChatPromptTemplate
StructuredOutputService        -> OutputParser
ToolDefinition                 -> Tool / StructuredTool
ToolRegistry                   -> tools list / 自建 Registry
ToolExecutor                   -> Agent 工具执行 + 自建权限控制
ChatService                    -> Chain / Runnable 编排
ToolCallingService             -> Agent
RAGService                     -> Retriever + RAG Chain
"""