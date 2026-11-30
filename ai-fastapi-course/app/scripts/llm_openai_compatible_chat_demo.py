import asyncio

import httpx

from app.core.config import settings

# OpenAI-compatible Chat Completions
async def main():
    if not settings.deepseek_api_key:
        raise RuntimeError("请先在 .env 中配置 DEEPSEEK_API_KEY")

    url = f"{settings.deepseek_base_url}/chat/completions"

    headers = {
        "Authorization": f"Bearer {settings.deepseek_api_key}",
        "Content-Type": "application/json",
    }

    payload = {
        "model": "deepseek-chat",
        "messages": [
            {
                "role": "system",
                "content": "你是一个专业的 AI Agent 课程助教。",
            },
            {
                "role": "user",
                "content": "请用一句话解释什么是 AI Agent。",
            },
        ],
        "temperature": 0.7,
        "stream": False,
    }

    async with httpx.AsyncClient(timeout=30) as client:
        response = await client.post(
            url,
            headers=headers,
            json=payload,
        )

    print("status_code:", response.status_code)  # 200
    print("response:")
    print(response.text)

    if response.status_code == 200:
        data = response.json()
        answer = data["choices"][0]["message"]["content"]
        usage = data.get("usage", {})

        print("answer:", answer)
        print("usage:", usage)


if __name__ == "__main__":
    asyncio.run(main())

"""
status_code: 200
response:
{
    "id":"df0d6e55-3d60-4fc0-b4b4-420a72b32f4c","object":"chat.completion",
    "created":1794830662,
    "model":"deepseek-flash",
    "choices":[{
        "index":0,
        "message":{
            "role":"assistant",
            "content":"AI Agent 是一个能感知环境、自主决策并调用工具采取行动以完成目标的智能系统。"
        },
        "logprobs":null,
        "finish_reason":"stop"
    }],
    "usage":{
        "prompt_tokens":23,
        "completion_tokens":21,
        "total_tokens":44,
        "prompt_tokens_details":{"cached_tokens":0},
        "prompt_cache_hit_tokens":0,
        "prompt_cache_miss_tokens":23
    },
    "system_fingerprint":"bc19ba97cbe016479903222bb1578db6"
}
answer: AI Agent 是一个能感知环境、自主决策并调用工具采取行动以完成目标的智能系统。
usage: {'prompt_tokens': 23, 'completion_tokens': 21, 'total_tokens': 44, 'prompt_tokens_details': {'cached_tokens': 0}, 'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 23}
"""