from langchain_core.messages import HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI

from app.core.config import settings


def create_chat_model() -> ChatOpenAI:
    if not settings.deepseek_api_key:
        raise RuntimeError("请先在 .env 中配置 DEEPSEEK_API_KEY")

    return ChatOpenAI(
        model="deepseek-chat",
        api_key=settings.deepseek_api_key,
        base_url=settings.deepseek_base_url,
        temperature=0.7,
    )


def main():
    model = create_chat_model()

    messages = [
        SystemMessage(content="你是一个专业 AI Agent 课程助教。"),
        HumanMessage(content="请用一句话解释 LangChain ChatModel。"),
    ]

    response = model.invoke(messages)
    print(response)
    print("response type:", type(response))   # response type: <class 'langchain_core.messages.ai.AIMessage'>
    print("response message type:", response.type)  # response message type: ai
    print("content:")
    print(response.content)
    print("metadata:")
    print(response.response_metadata)


if __name__ == "__main__":
    main()
"""
metadata:
{'token_usage': 
    {'completion_tokens': 46, 'prompt_tokens': 24, 'total_tokens': 70, 'completion_tokens_details': None, 
    'prompt_tokens_details':
        {'audio_tokens': None, 'cache_write_tokens': None, 'cached_tokens': 0, 'image_tokens': None, 'text_tokens': None}, 
    'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 24
    }, 
'model_provider': 'openai', 'model_name': 'deepseek-flash', 'system_fingerprint': 'bc19ba97cbe016479903222bb1578db6', 'id': '585292e7-7cf4-4a3f-bcc0-0f812ec795f5', 'finish_reason': 'stop', 'logprobs': None, 'normalized_finish_reason': 'stop'
}
"""