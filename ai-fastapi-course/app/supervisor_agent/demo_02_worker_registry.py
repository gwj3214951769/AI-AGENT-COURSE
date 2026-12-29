from app.supervisor_agent.service import supervisor_agent_service


def main():
    workers = supervisor_agent_service.list_workers()

    for worker in workers:
        print(worker)


if __name__ == "__main__":
    main()