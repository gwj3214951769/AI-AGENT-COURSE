from app.supervisor_agent.service import supervisor_agent_service


def main():
    result = supervisor_agent_service.run(
        user_goal=(
            "失败测试：帮我分析最近 3 个月销售数据，"
            "找出收入下降原因，并输出经营分析报告。"
        ),
        enable_review=True,
        enable_retry=True,
    )

    print("status:", result["status"])
    print("=" * 100)
    print("tasks:")
    for task in result["plan"]["tasks"]:
        print(
            task["title"],
            task["status"],
            "retry_count=",
            task["retry_count"],
            "error=",
            task["error_message"],
        )

    print("=" * 100)
    print("traces:")
    for trace in result["traces"]:
        print(trace["event"], trace["message"])


if __name__ == "__main__":
    main()