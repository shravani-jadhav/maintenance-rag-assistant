
import re


def split_documents(documents, chunk_size=700, chunk_overlap=100):
    """
    Split documents into sentence-aware chunks.

    Attempts to preserve complete sentences and paragraphs
    while maintaining overlap between consecutive chunks.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero.")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be between 0 and chunk_size."
        )

    chunks = []

    for document in documents:
        text = document["content"]
        source = document["source"]

        # Split document into paragraphs
        paragraphs = re.split(r"\n\s*\n", text.strip())

        units = []

        for paragraph in paragraphs:
            paragraph = paragraph.strip()

            if not paragraph:
                continue

            if len(paragraph) <= chunk_size:
                units.append(paragraph)
            else:
                # Split longer paragraphs into sentences
                sentences = re.split(
                    r"(?<=[.!?])\s+",
                    paragraph
                )

                for sentence in sentences:
                    sentence = sentence.strip()

                    if len(sentence) <= chunk_size:
                        if sentence:
                            units.append(sentence)
                    else:
                        # Fallback for unusually long sentences
                        for start in range(0, len(sentence), chunk_size):
                            part = sentence[start:start + chunk_size]
                            units.append(part)

        # Combine units into chunks
        start = 0

        while start < len(units):
            current_chunk = []
            current_length = 0
            end = start

            while end < len(units):
                unit = units[end]
                additional_length = len(unit) + (
                    1 if current_chunk else 0
                )

                if (
                    current_length + additional_length > chunk_size
                    and current_chunk
                ):
                    break

                current_chunk.append(unit)
                current_length += additional_length
                end += 1

            chunk_text = "\n\n".join(current_chunk)

            chunks.append({
                "content": chunk_text,
                "source": source
            })

            if end >= len(units):
                break

            # Move backwards to preserve approximate overlap
            next_start = end
            overlap_length = 0

            while next_start > start:
                previous_unit = units[next_start - 1]

                if overlap_length + len(previous_unit) > chunk_overlap:
                    break

                overlap_length += len(previous_unit)
                next_start -= 1

            # Always move forward to avoid an infinite loop
            start = max(start + 1, next_start)

    return chunks
