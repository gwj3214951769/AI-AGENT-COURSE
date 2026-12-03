from app.langgraph_persistence.graph_factory import build_memory_graph
from app.langgraph_persistence.schemas import create_initial_state


def main():
    app = build_memory_graph()

    config = {
        "configurable": {
            "thread_id": "thread_get_state_demo"
        }
    }

    app.invoke(
        create_initial_state("我的订单 10002 可以退款吗？"),
        config=config,
    )

    snapshot = app.get_state(config)  # 查看当前状态

    print("snapshot values:")
    print(snapshot.values) # values 是状态值。

    print("=" * 80)
    print("next:")
    print(snapshot.next)  # next 可以理解成后续待执行节点。

    print("=" * 80)
    print("config:")
    print(snapshot.config)  # config 里会包含当前 checkpoint 的配置。


if __name__ == "__main__":
    main()
    
"""
config:
{'configurable': {'thread_id': 'thread_get_state_demo', 'checkpoint_ns': '', 'checkpoint_id': '1f1ef0df-be1e-6941-8005-8a2cf07757cb'}}
"""