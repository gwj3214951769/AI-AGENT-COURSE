from langchain_core.messages import HumanMessage, SystemMessage

from app.langchain_models.model_factory import LangChainModelFactory


def main():
    model = LangChainModelFactory.create(
        provider="deepseek",
        model="deepseek-chat",
        temperature=0.3,
    )

    response = model.invoke([
        SystemMessage(content="你是一个专业 AI Agent 课程助教。"),
        HumanMessage(content="请用一句话解释 response_metadata。"),
    ])

    print("content:")
    print(response.content) # response_metadata 是伴随模型响应返回的附加信息字典，用于记录 token 用量、结束原因、模型名称等非正文的元数据。
    print("=" * 80)

    print("response_metadata:")
    print(response.response_metadata)
    print("=" * 80)

    print("usage_metadata:")
    print(response.usage_metadata) # {'input_tokens': 23, 'output_tokens': 32, 'total_tokens': 55, 'input_token_details': {'cache_read': 0}, 'output_token_details': {}}
    print("=" * 80)

    print("id:")
    print(response.id) # lc_run--01a20341-ba91-7622-a519-02c3cc9846e4-0


if __name__ == "__main__":
    main()