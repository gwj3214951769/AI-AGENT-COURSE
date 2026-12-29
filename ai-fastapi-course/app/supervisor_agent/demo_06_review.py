from dataclasses import asdict

from app.supervisor_agent.reviewer import SupervisorReviewer


def main():
    reviewer = SupervisorReviewer()

    answer = """
# Supervisor Agent 执行报告

Supervisor 负责任务拆解、Worker 调度和结果汇总。
任务拆解可以让复杂目标更容易执行。
Trace 可以帮助排查问题。
"""

    review = reviewer.review(
        user_goal="解释 Supervisor Agent 的价值",
        final_answer=answer,
    )

    print(asdict(review))


if __name__ == "__main__":
    main()