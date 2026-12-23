
from app.embeddings import generate_query_embedding
from app.vector_store import get_vector_collection


def retrieve_relevant_chunks(
    query: str,
    top_k: int = 3
) -> list[dict]:
    """
    Retrieve the most relevant document chunks
    from ChromaDB based on the user's query.
    """

    if not query or not query.strip():
        raise ValueError("Query cannot be empty.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # Step 1: Generate embedding for user query
    query_embedding = generate_query_embedding(query)

    # Step 2: Access existing ChromaDB collection
    collection = get_vector_collection()

    # Step 3: Search for similar document chunks
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=min(top_k, collection.count()),
        include=["documents", "metadatas", "distances"]
    )

    # Step 4: Format retrieved results
    retrieved_chunks = []

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]
    distances = results["distances"][0]

    for document, metadata, distance in zip(
        documents, metadatas, distances
    ):
        retrieved_chunks.append({
            "content": document,
            "source": metadata["source"],
            "chunk_index": metadata["chunk_index"],
            "distance": round(distance, 4)
        })

    return retrieved_chunks
