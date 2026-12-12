from langchain_community.document_loaders import TextLoader

loader = TextLoader(
    "data/employee-handbook.txt",
    encoding="utf-8",
)

documents = loader.load()

print(documents)