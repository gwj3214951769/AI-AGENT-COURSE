from langchain_core.tools import tool


@tool
def query_order(order_id: str) -> str:
    """根据订单号查询订单状态和物流信息。"""
    if order_id == "10001":
        return "订单 10001 已发货，物流公司顺丰，物流单号 SF10001。"

    return f"未查询到订单 {order_id}。"


def run_tool_demo():
    print("tool name:", query_order.name)  # tool name: query_order
    print("tool description:", query_order.description)  # tool description: 根据订单号查询订单状态和物流信息。
    print("tool args:", query_order.args) # tool args: {'order_id': {'title': 'Order Id', 'type': 'string'}}

    result = query_order.invoke({
        "order_id": "10001",
    })

    print("tool result:", result)  # tool result: 订单 10001 已发货，物流公司顺丰，物流单号 SF10001。


if __name__ == "__main__":
    run_tool_demo()