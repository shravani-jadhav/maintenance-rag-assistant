# Design Decisions – Maintenance RAG Assistant

## 1. Assumptions Made

The following assumptions were considered while designing and implementing the application:

1. **Limited Knowledge Base:** The application initially works with a small collection of maintenance-related text documents covering electric motors, conveyor systems, and industrial sensors.

2. **Document Format:** The knowledge-base documents are assumed to be plain text (.txt) files with readable and structured content.

3. **Query Scope:** Users are expected to ask questions related to the maintenance information available in the knowledge base.

4. **Embedding Model:** The `all-MiniLM-L6-v2` Sentence Transformers model is considered sufficient for generating semantic embeddings for this small-scale application.

5. **LLM Availability:** The Groq API is assumed to be accessible when generating responses. A valid API key and internet connection are required.

6. **Retrieval Strategy:** Retrieving the top 3 relevant chunks is considered a reasonable starting point for providing sufficient context to the LLM.

7. **Answer Grounding:** The LLM is instructed to generate responses only from retrieved document content. If the available context is insufficient, it should explicitly state that the knowledge base does not contain sufficient information.

8. **Single-User Usage:** The initial application is designed for demonstration and assessment purposes rather than concurrent enterprise usage.

## 2. Trade-offs Considered

Several design trade-offs were considered to keep the application simple, maintainable, and suitable for the assessment.

| Design Decision | Reason for Choosing | Trade-off |
|---|---|---|
| Sentence Transformers (`all-MiniLM-L6-v2`) | Lightweight embedding model with good semantic search capabilities. | May be less effective than larger domain-specific embedding models for complex technical terminology. |
| ChromaDB | Simple persistent vector database that does not require a separate database server. | May require additional infrastructure and configuration for large-scale production workloads. |
| Character-based chunk size with sentence-aware boundaries | Keeps chunks manageable while attempting to preserve complete sentences and context. | A fixed chunk size may not work equally well for every document structure. |
| Chunk size of 700 characters and overlap of 100 characters | Provides contextual continuity between consecutive chunks. | Overlap can introduce duplicated information and increase storage requirements. |
| Top-3 retrieval | Keeps the retrieved context concise and reduces unnecessary information sent to the LLM. | Relevant information may be missed if it appears outside the top 3 results. |
| Groq API | Provides convenient access to an LLM without requiring local LLM infrastructure. | Depends on network availability, API limits, pricing, and external service availability. |
| Streamlit | Enables rapid development of an interactive interface with minimal frontend code. | Offers less flexibility and customization than a dedicated frontend framework. |
| Local document storage | Makes the knowledge base easy to manage and update. | Does not provide centralized document management or access control. |

## 3. Improvements for Production

If this application were extended into a production-ready industrial maintenance assistant, I would focus on the following improvements.

### 3.1 Document Processing

- Add support for PDF, DOCX, and other maintenance-manual formats.
- Implement robust text extraction and preprocessing.
- Preserve document structure, headings, tables, and metadata.
- Introduce document versioning to track knowledge-base updates.

### 3.2 Retrieval Optimization

- Evaluate different embedding models, including domain-specific models.
- Implement hybrid search combining semantic search and keyword-based retrieval.
- Experiment with dynamic chunk sizes and overlap based on document structure.
- Introduce a cross-encoder reranker to improve retrieval relevance.
- Tune the number of retrieved chunks based on query complexity.
- Add a calibrated relevance threshold to reduce irrelevant retrieval results.

### 3.3 Answer Quality and Reliability

- Implement automated evaluation using retrieval precision, recall, and answer faithfulness metrics.
- Add citation-level references linking generated answers to specific document sections.
- Improve out-of-scope query detection instead of relying exclusively on LLM instructions.
- Add protection against prompt injection in retrieved documents.
- Introduce response validation to identify unsupported claims.
- Provide clear fallback responses when relevant information is unavailable.

### 3.4 Scalability and Performance

- Optimize embedding generation through batching and caching.
- Avoid unnecessary re-embedding when existing documents have not changed.
- Implement asynchronous processing for document ingestion and LLM requests.
- Introduce scalable vector database infrastructure if the knowledge base grows significantly.
- Add caching for frequently asked questions.

### 3.5 Security and Monitoring

- Store API keys and secrets using secure environment or secrets management.
- Implement authentication and role-based access control.
- Add input validation, request limits, and API rate limiting.
- Maintain structured logs for queries, retrieval results, errors, and response latency.
- Monitor API usage, system performance, and retrieval quality.
- Avoid logging sensitive operational information unnecessarily.

### 3.6 User Experience

- Add document upload and knowledge-base management functionality.
- Allow users to filter information by equipment type.
- Display precise source citations alongside generated answers.
- Provide feedback options to evaluate answer usefulness.
- Add conversation history and exportable maintenance reports.

## 4. Conclusion

The Maintenance RAG Assistant demonstrates the fundamental Retrieval-Augmented Generation workflow, including document loading, chunking, embedding generation, vector storage, semantic retrieval, and context-grounded answer generation.

The current implementation prioritizes simplicity, modularity, and transparency to demonstrate the core concepts effectively.

For production deployment, the primary focus would be improving retrieval accuracy, answer reliability, security, scalability, and document management while ensuring that generated maintenance recommendations remain traceable to verified knowledge-base sources.

