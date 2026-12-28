from dataclasses import asdict

from app.multi_agent_intro.agents import ReviewerAgent


def main():
    draft = """
# 报告草稿

Multi-Agent 的价值在于分工。
单 Agent 在复杂任务中容易遇到上下文污染和工具选择问题。
Trace 可以帮助系统排查执行过程。
"""

    reviewer = ReviewerAgent()
    review = reviewer.review(draft)

    print(asdict(review))


if __name__ == "__main__":
    main()