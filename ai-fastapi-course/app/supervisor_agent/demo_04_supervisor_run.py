from app.supervisor_agent.service import supervisor_agent_service


def main():
    result = supervisor_agent_service.run(
        user_goal="帮我解释 Supervisor Agent 的作用，并输出一份结构化说明。",
        enable_review=True,
        enable_retry=True,
    )

    print("status:", result["status"])
    print("=" * 100)
    print("final_answer:")
    print(result["final_answer"])
    print("=" * 100)
    print("traces:")
    for trace in result["traces"]:
        print(trace["event"], trace["message"])


if __name__ == "__main__":
    main()