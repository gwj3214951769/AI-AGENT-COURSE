import httpx


def create_llm_http_client(timeout_seconds: float = 60) -> httpx.AsyncClient:
    timeout = httpx.Timeout(
        connect=10,  # 建立 TCP 连接的超时
        read=timeout_seconds,  # 等待/读取响应数据的超时
        write=10,   # 发送请求体的超时
        pool=10,    # 从连接池获取连接的超时
    )

    return httpx.AsyncClient(timeout=timeout)