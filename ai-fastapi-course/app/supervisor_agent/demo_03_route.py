from app.supervisor_agent.service import supervisor_agent_service


def main():
    cases = [
        {
            "task_title": "分析销售数据",
            "task_description": "计算收入、订单量和转化率变化。",
            "preferred_role": "data_analyst",
        },
        {
            "task_title": "生成报告",
            "task_description": "输出结构化经营分析报告。",
            "preferred_role": "writer",
        },
        {
            "task_title": "整理背景",
            "task_description": "整理行业背景和业务上下文。",
            "preferred_role": "researcher",
        },
    ]

    for case in cases:
        decision = supervisor_agent_service.route_task(**case)
        print(decision)


if __name__ == "__main__":
    main()