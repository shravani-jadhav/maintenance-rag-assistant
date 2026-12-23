from pathlib import Path

def load_documents():
    """
    Load all text documents from the knowledge_base folder.
    Returns a list of dictionaries containing document text and metadata.
    """

    project_root = Path(__file__).resolve().parents[1]
    knowledge_base = project_root / "knowledge_base"

    documents = []

    for file_path in knowledge_base.glob("*.txt"):
        content = file_path.read_text(encoding="utf-8")

        if content.strip():
            documents.append({
                "content": content,
                "source": file_path.name
            })

    if not documents:
        raise ValueError("No maintenance documents found in knowledge_base.")

    return documents