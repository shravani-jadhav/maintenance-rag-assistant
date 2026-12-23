from app.document_loader import load_documents
from app.chunking import split_documents
from app.vector_store import build_vector_store


def ingest_knowledge_base():
    """
    Load, chunk, embed and store maintenance documents.
    """

    print("\nStarting knowledge base ingestion...")

    # Step 1: Load documents
    documents = load_documents()
    print(f"Documents loaded: {len(documents)}")

    # Step 2: Split documents into chunks
    chunks = split_documents(documents)
    print(f"Chunks generated: {len(chunks)}")

    # Step 3: Generate embeddings and store in ChromaDB
    collection = build_vector_store(chunks)

    print("\nKnowledge base ingestion completed successfully.")

    return collection


if __name__ == "__main__":
    ingest_knowledge_base()
