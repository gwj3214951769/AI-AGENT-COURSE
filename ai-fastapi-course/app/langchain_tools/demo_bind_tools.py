from langchain_core.messages import HumanMessage, SystemMessage

from app.langchain_models.model_factory import LangChainModelFactory
from app.langchain_tools.registry import langchain_tool_registry


def main():
    model = LangChainModelFactory.create(
        provider="deepseek",
        model="deepseek-chat",
        temperature=0,
    )

    tools = langchain_tool_registry.get_many([
        "query_order",
        "query_logistics",
        "transfer_human",
    ])

    model_with_tools = model.bind_tools(tools)    # model.bind_tools(tools, tool_choice="query_order") tool_choice=强制使用的工具 或 tool_choice="auto"自动选择

    response = model_with_tools.invoke([
        SystemMessage(
            content=(
                "你是一个跨境电商客服助手。\n"
                "当用户询问订单状态时，优先调用工具查询真实信息。\n"
                "不要编造订单状态。"
            )
        ),
        HumanMessage(
            content="帮我查一下订单 10001 到哪了？"
        ),
    ])

    print("content:")   
    print(response.content)
    print("=" * 80)

    print("tool_calls:")
    print(response.tool_calls) #  [{'name': 'query_order', 'args': {'order_id': '10001'}, 'id': 'call_00_o1nQJrHURUVnbl0GoJVf3405', 'type': 'tool_call'}]

    if response.tool_calls:
        for tool_call in response.tool_calls:
            print(tool_call)  # name': 'query_order', 'args': {'order_id': '10001'}, 'id': 'call_00_o1nQJrHURUVnbl0GoJVf3405', 'type': 'tool_call'}
            print("tool name:", tool_call["name"]) # tool name: query_order
            print("tool args:", tool_call["args"])  # tool args: {'order_id': '10001'}
            print("tool id:", tool_call["id"])  # tool id: call_00_o1nQJrHURUVnbl0GoJVf3405


if __name__ == "__main__":
    main()