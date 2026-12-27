from app.enterprise_mcp_agent.service import enterprise_mcp_agent_service


def main():
    print("servers:")
    for server in enterprise_mcp_agent_service.list_servers():
        print(server["server_name"], server["description"])

    print("=" * 100)
    print("customer_service tools:")
    for tool in enterprise_mcp_agent_service.list_tools("customer_service"):
        print(tool.get("full_name"), tool.get("risk_level"), tool.get("required_roles"))

    print("=" * 100)
    print("admin tools:")
    for tool in enterprise_mcp_agent_service.list_tools("admin"):
        print(tool.get("full_name"), tool.get("risk_level"), tool.get("required_roles"))


if __name__ == "__main__":
    main()