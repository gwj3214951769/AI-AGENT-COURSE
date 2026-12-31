from app.data_analysis_multi_agent.service import (
    data_analysis_multi_agent_service,
)


def main():
    result = data_analysis_multi_agent_service.run(
        user_goal=(
            "帮我分析最近 3 个月销售数据，找出收入下降原因，"
            "并给出下个月增长建议。"
        ),
        use_sample_data=True,
        enable_review=True,
    )

    print("metrics:")
    print(result["metrics"])

    print("=" * 100)
    print("insights:")
    for insight in result["insights"]:
        print(insight)

    print("=" * 100)
    print("charts:")
    for chart in result["charts"]:
        print(chart["chart_id"], chart["title"])

    print("=" * 100)
    print("review:")
    print(result["review"])

    print("=" * 100)
    print("trace:")
    for item in result["trace"]:
        print("-", item)

    print("=" * 100)
    print("report:")
    print(result["report_markdown"])


if __name__ == "__main__":
    main()