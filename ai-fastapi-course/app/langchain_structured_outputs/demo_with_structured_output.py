from langchain_core.messages import HumanMessage, SystemMessage

from app.langchain_models.model_factory import LangChainModelFactory
from app.langchain_structured_outputs.schemas import IntentClassificationResult


def main():
    model = LangChainModelFactory.create(
        provider="deepseek",
        model="deepseek-chat",
        temperature=0,
    )

    structured_model = model.with_structured_output(
        IntentClassificationResult,
         method="function_calling",
        #  include_raw=True  # 默认False
    )

    result = structured_model.invoke([
        SystemMessage(
            content=(
                "你是一个电商客服意图识别器。\n"
                "请根据用户问题输出结构化分类结果。"
            )
        ),
        HumanMessage(
            content="我的订单怎么还没发货？"
        ),
    ])

    print("result type:", type(result)) # result type: <class 'app.langchain_structured_outputs.schemas.IntentClassificationResult'>
    print(result.model_dump()) # {'intent': 'logistics', 'confidence': 0.85, 'need_order_id': True, 'reply_strategy': 'ask_order_id', 'reason': '用户询问订单发货状态，属于物流/发货进度问题；需订单号才能查询具体发货情况。'}
    # print(result["raw"].tool_calls[0]["args"])

if __name__ == "__main__":
    main()
    
"""nclude_raw=True 是 with_structured_output() 的一个开关，
作用非常明确：把“模型调用”和“结果解析”这两步解耦，让你同时拿到原始响应和解析结果，
并且解析失败时不再抛异常。
esult = structured_model.invoke([...])

# result 永远是这个形状：
{
    "raw": AIMessage(...),              # 模型原始响应
    "parsed": IntentClassificationResult(...) | None,  # 解析结果
    "parsing_error": None | Exception,  # 解析错误
}
"""