from app.data_analysis_multi_agent.agents import DataAgent


def main():
    agent = DataAgent()

    result = agent.run(
        csv_text=None,
        use_sample_data=True,
    )

    print("status:", result.status)
    print("summary:", result.summary)

    output = result.output
    print("quality:", output["quality"])
    print("first_record:", output["records"][0])


if __name__ == "__main__":
    main()