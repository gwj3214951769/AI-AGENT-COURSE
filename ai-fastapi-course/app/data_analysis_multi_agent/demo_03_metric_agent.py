from app.data_analysis_multi_agent.agents import (
    DataAgent,
    MetricAgent,
)


def main():
    data_result = DataAgent().run(
        csv_text=None,
        use_sample_data=True,
    )

    records = data_result.output["records"]

    metric_result = MetricAgent().run(records)

    print("status:", metric_result.status)
    print("summary:", metric_result.summary)
    print(metric_result.output)


if __name__ == "__main__":
    main()