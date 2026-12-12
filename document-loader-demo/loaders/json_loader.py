from langchain_community.document_loaders import JSONLoader

def load_json(file_path: str):
    loader = JSONLoader(
        file_path=file_path,
        jq_schema=".policies[]",  # .policies[] 等价于先 .policies 再 .[]  将数组拆成一个个独立元素
        content_key="content",
        metadata_func=lambda record, metadata: {
            **metadata,
            "title": record.get("title"),
            "document_type": "json",
        },
    )

    documents = loader.load()

    for document in documents:
        print(document.page_content)
        print(document.metadata)

    return documents


if __name__ == "__main__":
    load_json("data/employee-handbook.json")
    
"""
员工申请年假需要提前三个工作日提交申请。
{'source': 'D:\\py1\\AI-AGENT-COURSE\\document-loader-demo\\data\\employee-handbook.json', 'seq_num': 1, 'title': '年假制度', 'document_type': 'json'}
员工申请病假需要提交医院相关证明。
{'source': 'D:\\py1\\AI-AGENT-COURSE\\document-loader-demo\\data\\employee-handbook.json', 'seq_num': 2, 'title': '病假制度', 'document_type': 'json'}
"""