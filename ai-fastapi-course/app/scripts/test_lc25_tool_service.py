import asyncio
import json

from app.langchain_tools.service import langchain_tool_calling_service


async def main():
    result = await langchain_tool_calling_service.run_ecommerce_customer_service(
        user_question="帮我查一下订单 10001 到哪了？",
        provider="deepseek",
        model_name="deepseek-chat",
    )

    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
    
    
"""
{
  "answer": "您好，订单 10001 目前状态为**已发货**，承运快递公司为**顺丰**，物流单号是 **SF10001**。\n\n最新物流信息：包裹已到达成都高新区中转站。\n\n如需进一步了解派送进度，可凭单号在顺丰官网查询，或随时联系我们。",
  "tool_calls": [
    {
      "name": "query_order",
      "args": {
        "order_id": "10001"
      },
      "id": "call_00_hV8gJL3fMHWlccnXKo0u8163",
      "type": "tool_call"
    }
  ],
  "tool_messages": [
    {
      "tool_call_id": "call_00_hV8gJL3fMHWlccnXKo0u8163",
      "name": "query_order",
      "content": "{'success': True, 'data': QueryOrderResult(order_id='10001', status='shipped', status_text='已发货', tracking_company='顺丰', tracking_no='SF10001', latest_event='包裹已到达成都高新区中转站。')}"
    }
  ],
  "metadata": {
    "used_tools": true,
    "provider": "deepseek",
    "model": "deepseek-chat"
  }
}
"""