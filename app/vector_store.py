
import chromadb
from pathlib import Path

from app.embeddings import generate_embeddings


COLLECTION_NAME = "maintenance_knowledge"


def get_chroma_client():
    """
    Create a persistent ChromaDB client.
    """

    project_root = Path(__file__).resolve().parents[1]
    database_path = project_root / "data" / "chroma_db"

    database_path.mkdir(parents=True, exist_ok=True)

    client = chromadb.PersistentClient(
        path=str(database_path)
    )

    return client


def build_vector_store(chunks: list[dict]):
    """
    Generate embeddings and store document chunks in ChromaDB.
    """

    if not chunks:
        raise ValueError("No document chunks provided.")

    client = get_chroma_client()

    # Remove the old collection to avoid duplicate records
    try:
        client.delete_collection(name=COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    texts = [chunk["content"] for chunk in chunks]

    # Generate embeddings
    embeddings = generate_embeddings(texts)

    # Prepare unique IDs and metadata
    ids = [f"chunk_{index}" for index in range(len(chunks))]

    metadatas = [
        {
            "source": chunk["source"],
            "chunk_index": index
        }
        for index, chunk in enumerate(chunks)
    ]

    # Store everything in ChromaDB
    collection.add(
        ids=ids,
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print(f"\nSuccessfully stored {len(chunks)} chunks in ChromaDB.")

    return collection


def get_vector_collection():
    """
    Retrieve the existing persistent ChromaDB collection.
    """

    client = get_chroma_client()

    return client.get_collection(
        name=COLLECTION_NAME
    )
