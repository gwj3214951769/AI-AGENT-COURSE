from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.prompts import ChatPromptTemplate

from app.langchain_models.model_factory import LangChainModelFactory
from app.langchain_structured_outputs.schemas import IntentClassificationResult


def main():
    parser = PydanticOutputParser(
        pydantic_object=IntentClassificationResult,
    )

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            (
                "你是一个电商客服意图识别器。\n"
                "你必须根据格式要求输出结构化结果。\n"
                "不要输出 Markdown，不要输出解释。\n"
                "{format_instructions}"
            ),
        ),
        (
            "human",
            "用户问题：{user_question}",
        ),
    ]).partial(
        format_instructions=parser.get_format_instructions()
    )

    model = LangChainModelFactory.create(
        provider="deepseek",
        model="deepseek-chat",
        temperature=0,
    )

    chain = prompt | model | parser

    result = chain.invoke({
        "user_question": "我的订单怎么还没发货？",
    })

    print("result type:", type(result))   # result type: <class 'app.langchain_structured_outputs.schemas.IntentClassificationResult'>
    print(result.model_dump()) # {'intent': 'logistics', 'confidence': 0.95, 'need_order_id': True, 'reply_strategy': 'ask_order_id', 'reason': '用户询问订单发货状态，属于物流查询，需要订单号才能查询具体发货情况'}


if __name__ == "__main__":
    main()