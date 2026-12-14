from pathlib import Path
import hashlib
from langchain_chroma import Chroma
from backend.ingestion.embedding import embedding_model
from backend.ingestion.chunking import create_chunks

BASE_DIR = Path(__file__).resolve().parents[2]

DB_FOLDER = BASE_DIR / "chroma_db"

COLLECTION_NAME = "legal_documents"

# function Generate a unique ID for each chunk
def generate_chunk_id(chunk):

    source = chunk.metadata.get("source", "")
    page_number = chunk.metadata.get("page_number", 0)

    unique_text = (
        f"{source}_{page_number}_{chunk.page_content}"
    )

    return hashlib.sha256(
        unique_text.encode("utf-8")
    ).hexdigest()

#  function to Create and store the vector database
def create_vector_database():

    chunks = create_chunks()

    if not chunks:
        print("No chunks available!")
        return None

    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=str(DB_FOLDER)
    )

    chunk_ids = [
        generate_chunk_id(chunk)
        for chunk in chunks
    ]

    vector_store.add_documents(
        documents=chunks,
        ids=chunk_ids
    )

    print("\nVector Database Created Successfully!")
    print("Database Location:", DB_FOLDER)
    print("Total vectors stored:",vector_store._collection.count())

    return vector_store

# function to Load an existing vector database
def load_vector_database():
    if not DB_FOLDER.exists():
        print("Vector database does not exist!")
        return None
    vector_store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=embedding_model,
        persist_directory=str(DB_FOLDER)
    )
    print("Existing Vector Database Loaded!")
    return vector_store

