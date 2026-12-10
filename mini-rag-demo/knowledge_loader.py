from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


def load_knowledge_documents():
    file_path = Path(
        "data/employee-handbook.txt"
    )
    
    text = file_path.read_text(
        encoding="utf-8"
    )

    document = Document(
        page_content=text,
        metadata={
            "source": file_path.name,
            "document_id": "employee-handbook",
            "category": "company-policy",
        },
    )

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50,
        separators=[
            "\n\n",
            "\n",
            "。",
            "！",
            "？",
            "；",
            "，",
            " ",
            "",
        ],
    )

    chunks = splitter.split_documents(
        [document]
    )

    print(f"原始文档长度：{len(text)}")
    print(f"Chunk 数量：{len(chunks)}")

    return chunks