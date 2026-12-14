from backend.vectorestore.database import load_vector_database

# function to retrieve relevant documents
def retrieve_documents(query, k=2):

    vector_db = load_vector_database()

    if vector_db is None:
        print("Vector database not found!")
        return []

    results = vector_db.similarity_search(
        query, k=k
    )

    return results
