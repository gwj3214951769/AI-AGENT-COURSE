from app.supervisor_agent.service import supervisor_agent_service


def main():
    result = supervisor_agent_service.run(
        user_goal=(
            "帮我分析最近 3 个月销售数据，找出收入下降原因，"
            "并输出一份经营分析报告，同时说明 Supervisor Agent 如何调度多个 Worker。"
        ),
        enable_review=True,
        enable_retry=True,
    )

    print("status:", result["status"])
    print("=" * 100)

    print("plan:")
    print("plan_id:", result["plan"]["plan_id"])
    for task in result["plan"]["tasks"]:
        print(
            "-",
            task["title"],
            task["preferred_role"],
            task["dependencies"],
            task["status"],
        )

    print("=" * 100)
    print("worker_outputs:")
    for output in result["worker_outputs"]:
        print(output["role"], output["summary"])

    print("=" * 100)
    print("review:")
    print(result["review"])

    print("=" * 100)
    print("traces:")
    for trace in result["traces"]:
        print(trace["event"], trace["message"])

    print("=" * 100)
    print("final_answer:")
    print(result["final_answer"])


if __name__ == "__main__":
    main()