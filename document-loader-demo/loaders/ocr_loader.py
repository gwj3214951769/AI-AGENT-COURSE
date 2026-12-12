from pathlib import Path

import fitz
import pytesseract

from PIL import Image

from langchain_core.documents import Document


def load_scanned_pdf(file_path: str):
    path = Path(file_path)

    pdf = fitz.open(path)

    documents = []

    for page_index, page in enumerate(pdf):
        pixmap = page.get_pixmap(
            dpi=200,
        )

        image_path = (
            f"/tmp/pdf_page_{page_index}.png"
        )

        pixmap.save(image_path)

        image = Image.open(image_path)

        text = pytesseract.image_to_string(
            image,
            lang="chi_sim+eng",
        )

        documents.append(
            Document(
                page_content=text,
                metadata={
                    "source": path.name,
                    "page": page_index,
                    "document_type": "scanned_pdf",
                },
            )
        )

    pdf.close()

    return documents


if __name__ == "__main__":
    documents = load_scanned_pdf(
        "data/scanned-contract.pdf"
    )

    for document in documents:
        print(document.page_content)