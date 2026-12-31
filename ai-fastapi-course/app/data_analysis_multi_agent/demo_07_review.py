from app.data_analysis_multi_agent.service import (
    data_analysis_multi_agent_service,
)


def main():
    result = data_analysis_multi_agent_service.run(
        user_goal="帮我生成销售数据分析报告，并检查报告质量。",
        use_sample_data=True,
        enable_review=True,
    )

    print(result["review"])


if __name__ == "__main__":
    main()