from vector_store import build_vector_store


def build_retriever():
    vector_store = build_vector_store()

    retriever = vector_store.as_retriever(
        search_kwargs={
            "k": 3,
        }
    )

    return retriever


if __name__ == "__main__":
    retriever = build_retriever()

    results = retriever.invoke(
        "员工申请年假需要提前多久？"
    )

    for document in results:
        print(document.page_content)
        print(document.metadata)