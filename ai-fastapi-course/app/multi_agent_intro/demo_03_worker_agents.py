from dataclasses import asdict

from app.multi_agent_intro.agents import (
    DataAnalystAgent,
    ResearchAgent,
    WriterAgent,
)
from app.multi_agent_intro.schemas import AgentRole, MultiAgentTask


def main():
    context = "用户想了解 Multi-Agent 为什么出现，以及它如何解决复杂任务分工问题。"

    tasks = [
        MultiAgentTask(
            task_id="task_research",
            title="背景资料整理",
            description="整理 Multi-Agent 出现的原因。",
            assigned_role=AgentRole.RESEARCHER,
        ),
        MultiAgentTask(
            task_id="task_data",
            title="数据分析思路",
            description="整理复杂数据分析任务为什么适合 Multi-Agent。",
            assigned_role=AgentRole.DATA_ANALYST,
        ),
        MultiAgentTask(
            task_id="task_writer",
            title="报告写作",
            description="生成报告草稿。",
            assigned_role=AgentRole.WRITER,
        ),
    ]

    workers = [
        ResearchAgent(),
        DataAnalystAgent(),
        WriterAgent(),
    ]

    for worker, task in zip(workers, tasks):
        result = worker.run(
            task=task,
            context=context,
        )
        print(asdict(result))
        print("=" * 100)


if __name__ == "__main__":
    main()