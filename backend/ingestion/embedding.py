from langchain_huggingface import HuggingFaceEmbeddings
from backend.ingestion.chunking import create_chunks

embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# function to creatiion of embeddings
def create_embeddings():

    chunks = create_chunks()

    if not chunks:
        print("No chunks available for embedding!")
        return []

    texts = [chunk.page_content for chunk in chunks]

    vectors = embedding_model.embed_documents(texts)

    print("\nEmbedding Generation Completed!")
    print("Total chunks:", len(chunks))
    print("Total vectors:", len(vectors))
    print("Vector dimensions:", len(vectors[0]))

    return vectors
