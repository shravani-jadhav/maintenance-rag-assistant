# Maintenance RAG Assistant

A Retrieval-Augmented Generation (RAG) application that answers industrial maintenance-related questions using a custom knowledge base of maintenance documents.

The application retrieves relevant document chunks using semantic similarity search and generates context-grounded answers using a Large Language Model (LLM). It also displays the retrieved sources and context used to generate each answer, improving transparency and traceability.

## Features

- **Document Loading:** Loads maintenance-related text documents from a local knowledge base.
- **Document Chunking:** Splits documents into smaller, overlapping chunks while preserving sentence boundaries where possible.
- **Text Embeddings:** Converts document chunks and user queries into vector embeddings using Sentence Transformers.
- **Vector Database:** Stores and manages embeddings using ChromaDB.
- **Semantic Search:** Retrieves the most relevant document chunks based on the user's query.
- **LLM-Based Generation:** Uses Groq API to generate answers grounded in retrieved document context.
- **Context-Aware Responses:** Avoids generating unsupported answers when the knowledge base lacks sufficient information.
- **Source Transparency:** Displays retrieved document chunks, source filenames, chunk indexes, and cosine distances.
- **Interactive Interface:** Provides a conversational interface using Streamlit.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| LLM API | Groq |
| LLM Model | openai/gpt-oss-20b |
| Embedding Model | sentence-transformers/all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| Frontend | Streamlit |
| Environment Management | python-dotenv |

## Project Architecture

```text
Maintenance-RAG-Assistant/
│
├── app/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retriever.py
│   └── generator.py
│
├── knowledge_base/
│   ├── motor_maintenance.txt
│   ├── conveyor_maintenance.txt
│   └── sensor_maintenance.txt
│
├── data/
│   └── chroma_db/
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
├── ingest.py
├── main.py
├── DESIGN_DECISION.md
└── README.md
```

## How It Works

The application follows a standard Retrieval-Augmented Generation workflow.

1. **Document Loading:** Loads maintenance documents from the `knowledge_base/` directory.
2. **Chunking:** Splits documents into smaller text chunks with overlapping content to preserve context.
3. **Embedding Generation:** Uses the Sentence Transformers model to convert chunks into numerical vector representations.
4. **Vector Storage:** Stores document chunks, embeddings, and metadata in a persistent ChromaDB collection.
5. **Query Embedding:** Converts the user's question into an embedding using the same embedding model.
6. **Semantic Retrieval:** Performs similarity search in ChromaDB and retrieves the top 3 relevant chunks.
7. **Answer Generation:** Sends the retrieved context and user question to the Groq LLM.
8. **Response Display:** Displays the generated answer along with the retrieved document chunks and their source information.

### RAG Workflow

```text
       Maintenance Documents
                 |
                 v
          Document Loading
                 |
                 v
           Text Chunking
                 |
                 v
        Embedding Generation
                 |
                 v
           ChromaDB Store
                 |
                 |
User Query       |
     |           |
     v           |
Query Embedding  |
     |           |
     v           |
Semantic Search <-
     |
     v
Retrieve Top 3 Relevant Chunks
     |
     v
   Groq LLM
     |
     v
Grounded Answer
     |
     v
  Streamlit UI
     |
     v
Display Answer + Retrieved Sources
```

## Knowledge Base

The application currently uses three maintenance-related documents:

| Document | Description |
|---|---|
| `motor_maintenance.txt` | Motor overheating, unusual noise, vibration, troubleshooting, and preventive maintenance. |
| `conveyor_maintenance.txt` | Conveyor belt slippage, misalignment, excessive noise, and maintenance procedures. |
| `sensor_maintenance.txt` | Sensor failures, incorrect readings, calibration, and troubleshooting. |

These documents form the knowledge base used for retrieval and answer generation.


## Application Screenshots

### 1. Maintenance Assistant Interface
The main interface where users can enter maintenance-related questions.

![Maintenance Assistant Interface](screenshots/maintenance-rag-assistant.png)

### 2. AI-Generated Response
Displays the generated answer based on relevant information retrieved from the maintenance knowledge base.

![AI-Generated Response](screenshots/maintenance-rag-assistant(2).png)
![AI-Generated Response](screenshots/maintenance-rag-assistant(3).png)

### 3. Retrieved Document Context
Displays the retrieved document chunks, source filenames, chunk indexes, and cosine distances used to generate the answer.

![Retrieved Document Context](screenshots/maintenance-rag-assistant(4).png)


## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/shravani-jadhav/maintenance-rag-assistant.git
```

```bash
cd maintenance-rag-assistant
```

### 2. Create a Virtual Environment

Using `uv`:

```bash
uv venv
```

Activate it in Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
uv pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Replace `your_groq_api_key` with your actual Groq API key.

### 5. Ingest the Knowledge Base

Run the ingestion script:

```bash
python ingest.py
```

This process:

- Loads maintenance documents.
- Splits documents into chunks.
- Generates embeddings.
- Stores chunks and embeddings in ChromaDB.

The vector database is persisted locally in `data/chroma_db/`.

Run ingestion again whenever you modify or add knowledge-base documents.

### 6. Launch the Application

```bash
streamlit run main.py
```

The application will open in your browser.

## Example Queries

Try asking the following questions:

**Motor Maintenance**
- Why is my electric motor overheating?
- What causes unusual noise in an electric motor?
- How can I prevent motor vibration?

**Conveyor Maintenance**
- What causes conveyor belt misalignment?
- Why does a conveyor belt slip?
- What should I inspect if a conveyor produces excessive noise?

**Sensor Maintenance**
- Why is my temperature sensor giving incorrect readings?
- What can cause intermittent sensor signals?
- How should industrial sensors be maintained?

**Out-of-Scope Query**
- What is the recommended oil viscosity for gearbox model X200?

If the retrieved context does not contain sufficient information, the assistant should indicate that the knowledge base cannot answer the question.

## Design Decisions

- **Sentence Transformers:** Uses a lightweight embedding model suitable for semantic search.
- **ChromaDB:** Provides persistent local vector storage without requiring a separately managed database server.
- **Cosine Similarity:** Uses cosine distance to compare query and document embeddings.
- **Top-K Retrieval:** Retrieves the three most relevant chunks for each query.
- **Context-Grounded Generation:** Instructs the LLM to answer using only retrieved document content.
- **Source Transparency:** Exposes retrieved chunks to help users understand the information behind generated answers.

## Limitations

- Answer quality depends on the completeness and accuracy of the knowledge base.
- Retrieval may return irrelevant chunks for ambiguous or unsupported queries.
- LLM-generated responses are not guaranteed to be factually correct.
- The current implementation uses a small, locally maintained set of text documents.
- The application requires an internet connection for Groq API calls and initial embedding-model downloads.

## Future Improvements

- Support PDF and DOCX document ingestion.
- Add document upload functionality through the Streamlit interface.
- Implement metadata-based filtering.
- Add retrieval relevance thresholds and improved out-of-scope detection.
- Support additional maintenance manuals and industrial equipment.
- Introduce automated evaluation of retrieval quality and answer faithfulness.

