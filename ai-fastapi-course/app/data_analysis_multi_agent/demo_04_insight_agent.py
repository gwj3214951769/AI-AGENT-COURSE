from app.data_analysis_multi_agent.agents import (
    DataAgent,
    InsightAgent,
    MetricAgent,
)


def main():
    records = DataAgent().run(
        csv_text=None,
        use_sample_data=True,
    ).output["records"]

    metrics = MetricAgent().run(records).output

    result = InsightAgent().run(metrics)

    print("status:", result.status)
    print("summary:", result.summary)

    for insight in result.output:
        print(insight)


if __name__ == "__main__":
    main()