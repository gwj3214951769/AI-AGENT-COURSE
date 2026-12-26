uv add langchain langchain-core langchain-openai  或  
pip install -U langchain langchain-core langchain-openai

uv add "langchain>=1.3,<1.4" "langchain-core>=1.5,<1.6" "langchain-openai>=1.5<1.6" "langgraph>=1.2,<1.3"

uv add "langchain-text-splitters" "langchain-chroma" "chromadb"
uv pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple pymupdf python-docx beautifulsoup4 lxml


uv add "langgraph-checkpoint-postgres" "psycopg[binary,pool]"

uv add "langgraph-supervisor"

uv add "langgraph-swarm"

uv pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple pymupdf python-docx beautifulsoup4 lxml

uv add python-multipart

uv pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple langchain-core langchain-community langchain-text-splitters pypdf docx2txt unstructured python-dotenv

uv add "mcp[cli]"

uv run mcp dev app/mcp_server_dev/simple_server.py

uv run mcp dev app/mcp_server_dev/enterprise_server.py --with-editable .

$env:PYTHONPATH="."; uv run mcp dev app/mcp_server_dev/enterprise_server.py