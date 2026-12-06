from langgraph.store.memory import InMemoryStore


def main():
    store = InMemoryStore()

    tenant_id = "tenant_001"
    user_id = "u_10001"

    namespace = (tenant_id, user_id, "preferences")
    
    # namespace = ("tenant_001", "u_10001", "preferences")
    # key = "answer_style"
    # value = {"content": "用户喜欢口语化、完整代码示例"}
    store.put(
        namespace,
        "answer_style",
        {
            "type": "preference",
            "content": "用户喜欢口语化、直接、代码完整的回答。",
            "confidence": 0.95,
            "source": "user_explicit_request",
        },
    )

    item = store.get(namespace, "answer_style")

    print("get memory:")
    print(item)

    print("=" * 80)

    items = store.search(namespace)
    print("items:", items)

    print("search memories:")
    for memory in items:
        print("key:", memory.key)
        print("value:", memory.value)
        print("-" * 80)


if __name__ == "__main__":
    main()
"""
get memory:
Item(namespace=['tenant_001', 'u_10001', 'preferences'], key='answer_style', value={'type': 'preference', 'content': '用户喜欢口语化、直接、代码完整的回答。', 'confidence': 0.95, 'source': 'user_explicit_request'}, created_at='2026-12-06T13:26:36.683230+00:00', updated_at='2026-12-06T13:26:36.683237+00:00')
================================================================================
items: [Item(namespace=['tenant_001', 'u_10001', 'preferences'], key='answer_style', value={'type': 'preference', 'content': '用户喜欢口语化、直接、代码完整的回答。', 'confidence': 0.95, 'source': 'user_explicit_request'}, created_at='2026-12-06T13:26:36.683230+00:00', updated_at='2026-12-06T13:26:36.683237+00:00', score=None)]
search memories:
key: answer_style
value: {'type': 'preference', 'content': '用户喜欢口语化、直接、代码完整的回答。', 'confidence': 0.95, 'source': 'user_explicit_request'}
"""