
from langchain_text_splitters import RecursiveCharacterTextSplitter
from backend.ingestion.pdf_processor import load_pdf_files

#function to create chuncks
def create_chunks():

    documents = load_pdf_files()

    if not documents:
        print("No documents available for chunking!")
        return []

    text_splitter = RecursiveCharacterTextSplitter(

        chunk_size=1000,
        chunk_overlap=200,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    print("\nChunking Completed!")
    print("Total documents loaded:", len(documents))
    print("Total chunks created:", len(chunks))

    return chunks
