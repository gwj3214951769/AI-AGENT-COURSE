from langchain_ollama import OllamaEmbeddings

from langchain_core.vectorstores import InMemoryVectorStore

from knowledge_loader import load_knowledge_documents


def build_vector_store():
    # 1. 创建 Embedding Model
    embeddings = OllamaEmbeddings(
        model="qwen3-embedding:0.6b",
        base_url="http://localhost:11434",
    )

    # 2. 创建 Vector Store
    vector_store = InMemoryVectorStore(
        embedding=embeddings
    )

    # 3. 加载文档
    documents = load_knowledge_documents()

    # 4. 文档向量入库
    vector_store.add_documents(
        documents=documents
    )

    print(
        f"成功构建知识库，文档数量：{len(documents)}"
    )

    return vector_store