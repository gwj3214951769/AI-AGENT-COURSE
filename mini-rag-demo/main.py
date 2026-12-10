from rag_chain import build_rag_chain


def main():
    rag = build_rag_chain()

    while True:
        question = input(
            "\n请输入问题（输入 exit 退出）："
        )

        if question.lower() == "exit":
            break

        result = rag(question)

        print("\n===== 回答 =====")
        print(result["answer"])

        print("\n===== 检索上下文 =====")
        print(result["context"])

        print("\n===== 来源 =====")

        for document in result["documents"]:
            print(document.metadata)


if __name__ == "__main__":
    main()