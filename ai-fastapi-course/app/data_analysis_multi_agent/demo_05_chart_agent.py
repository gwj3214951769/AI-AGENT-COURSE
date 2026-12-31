from app.data_analysis_multi_agent.agents import (
    ChartAgent,
    DataAgent,
    MetricAgent,
)


def main():
    records = DataAgent().run(
        csv_text=None,
        use_sample_data=True,
    ).output["records"]


    metrics = MetricAgent().run(records).output

    result = ChartAgent().run(metrics)

    print("status:", result.status)
    print("summary:", result.summary)

    for chart in result.output:
        print(chart.chart_id)
        print(chart.option)
        print("=" * 100)


if __name__ == "__main__":
    main()