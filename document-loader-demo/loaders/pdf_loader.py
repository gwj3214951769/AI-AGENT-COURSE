from pathlib import Path

from langchain_community.document_loaders import PyPDFLoader


def load_pdf(file_path: str):
    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(file_path)

    loader = PyPDFLoader(
        file_path=str(path),
        mode="page",   # page (默认值)：按页分割。PDF 的每一页都会被提取成一个独立的 Document 对象。
    )                   # single：整体加载。整个 PDF 文件会被合并成一个单一的 Document 对象。

    documents = loader.load()

    print(f"PDF 文件：{path.name}")
    print(f"解析页数：{len(documents)}")

    for document in documents:
        print("Page:", document.metadata.get("page"))
        print("Content:", document.page_content[:100])

    return documents


if __name__ == "__main__":
    load_pdf("data/employee-handbook.pdf")