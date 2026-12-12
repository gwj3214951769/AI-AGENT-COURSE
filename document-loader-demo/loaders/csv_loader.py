from langchain_community.document_loaders import CSVLoader

loader = CSVLoader(
    file_path="data/employee-handbook.csv",
    encoding="utf-8",
)

documents = loader.load()

for document in documents:
    print(document.page_content)
    print(document.metadata)