from pathlib import Path
from langchain_core.documents import Document
import fitz

BASE_DIR = Path(__file__).resolve().parents[2]

PDF_FOLDER = BASE_DIR / "docoment"

# function to read all PDF files
def load_pdf_files():

    documents = []

    pdf_files = list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        print(f"No PDF files found in: {PDF_FOLDER}")
        return []

    for pdf_path in pdf_files:

        print(f"\nReading: {pdf_path.name}")

        with fitz.open(pdf_path) as pdf:

            pdf_metadata = pdf.metadata or {}

            print("Total PDF pages:", len(pdf))

            for page_number, page in enumerate(pdf, start=1):

                text = page.get_text("text").strip()
                
                print(
                    f"Page {page_number}: "
                    f"{len(text)} characters extracted"
                )

                if not text:
                    continue

                metadata = {
                    "source": str(pdf_path.resolve()),
                    "file_name": pdf_path.name,
                    "document_title": (
                        pdf_metadata.get("title") or pdf_path.stem
                    ),
                    "author": pdf_metadata.get("author") or "Unknown",
                    "page_number": page_number,
                    "total_pages": len(pdf),
                    "file_type": "PDF",
                    "category": "Indian Law"
                }

                document = Document(
                    page_content=text,
                    metadata=metadata
                )
                
                documents.append(document)

    return documents

