from typing import Annotated, TypedDict

from langchain_core.messages import AIMessage, AnyMessage, HumanMessage
from langchain_core.messages.utils import (
    count_tokens_approximately,
    trim_messages,
)
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import END, START, StateGraph
from langgraph.graph.message import add_messages


class TrimMemoryState(TypedDict):
    messages: Annotated[list[AnyMessage], add_messages]
    final_answer: str


def chat_node(state: TrimMemoryState) -> dict:
    trimmed_messages = trim_messages(
        state["messages"],
        strategy="last",
        token_counter=count_tokens_approximately,
        max_tokens=128,
        start_on="human",
        end_on=("human", "ai"),
    )

    answer = (
        f"原始消息数量：{len(state['messages'])}，"
        f"裁剪后消息数量：{len(trimmed_messages)}。"
    )

    return {
        "messages": [
            AIMessage(content=answer)
        ],
        "final_answer": answer,
    }


def build_graph():
    graph = StateGraph(TrimMemoryState)

    graph.add_node("chat", chat_node)

    graph.add_edge(START, "chat")
    graph.add_edge("chat", END)

    checkpointer = InMemorySaver()

    return graph.compile(checkpointer=checkpointer)


def main():
    app = build_graph()

    config = {
        "configurable": {
            "thread_id": "thread_trim_messages_demo"
        }
    }

    questions = [
        "第一轮：我叫大伟。",
        "第二轮：我在学习 LangGraph。",
        "第三轮：我想做电商客服 Agent。",
        "第四轮：我想让回答更口语化。",
        "第五轮：请总结一下你现在记住了什么。",
    ]

    for question in questions:
        result = app.invoke(
            {
                "messages": [
                    HumanMessage(content=question)
                ],
                "final_answer": "",
            },
            config=config,
        )

        print("question:", question)
        print("final_answer:", result["final_answer"])
        print("total_messages:", len(result["messages"]))
        print("=" * 80)


if __name__ == "__main__":
    main()
    
"""
def trim_messages(
    messages: Iterable[MessageLikeRepresentation] | PromptValue,
    *,
    max_tokens: int,
    token_counter: Callable[[list[BaseMessage]], int] | ... | Literal["approximate"],
    strategy: Literal["first", "last"] = "last",
    allow_partial: bool = False,
    end_on: str | type[BaseMessage] | Sequence[str | type[BaseMessage]] | None = None,
    start_on: str | type[BaseMessage] | Sequence[str | type[BaseMessage]] | None = None,
    include_system: bool = False,
    text_splitter: ... | None = None,
) -> list[BaseMessage]
messages (必需)
待裁剪的消息列表（通常来自 state["messages"]）。

max_tokens (必需)
裁剪后允许的最大 token 数量。你的代码中设为 128，意味着裁剪后的历史总 token 数不能超过 128。

token_counter (必需)
用于计算消息 token 数的函数或方法。它决定了“token”的计量方式。

strategy (默认 "last")
裁剪方向，决定保留哪一端的消息。

"last"：保留最新的消息，从后往前累积 token，丢弃旧消息。你的代码使用了此策略，这对于多轮对话至关重要，确保模型能看到最近的交互上下文。

"first"：保留最早的消息，从前往后累积。

start_on (默认 None)
确保裁剪后的消息列表以指定类型开始。

end_on (默认 None)
确保裁剪后的消息列表以指定类型结束。

include_system (默认 False)
是否保留原始历史中的 SystemMessage。

SystemMessage 通常包含对模型的全局指令（如角色设定）。默认的 False 可能会在裁剪时将其丢弃。

allow_partial (默认 False)
当一条消息的 token 数超过剩余空间时，是否允许部分截取该消息。

默认 False 表示要么完整保留一条消息，要么完全丢弃，以保证消息的完整性。这通常是你期望的行为。

text_splitter (默认 None)
当 allow_partial=True 时，用于分割消息内容的工具。默认 None 时，LangChain 会使用简单的字符分割。你一般无需关心此参数，除非需要对部分保留的消息进行精细控制。
"""