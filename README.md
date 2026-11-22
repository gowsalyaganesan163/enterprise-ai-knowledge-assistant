# Enterprise AI Knowledge Assistant

### A Flask-Based Hybrid RAG System with Semantic Search, Keyword Retrieval, Reranking, and Grounded Responses

An AI-powered knowledge assistant that allows users to upload enterprise documents and retrieve relevant information using semantic search, keyword search, and machine-learning-based reranking.

The system combines **FAISS vector search, BM25 keyword retrieval, Sentence Transformers embeddings, and Cross-Encoder reranking** to improve the relevance of retrieved document passages.

---

## Overview

Enterprise documents often contain large amounts of information that are difficult to search manually. Traditional keyword search can miss semantically related information, while purely semantic retrieval may overlook exact terms and phrases.

This project addresses these limitations through a Retrieval-Augmented Generation (RAG) architecture that combines semantic and keyword-based retrieval to find relevant information from uploaded documents.

The retrieved passages can then be used to generate grounded responses. When the LLM service is unavailable, the application provides a fallback response using retrieved document content.

---

## Key Features

- **Document Upload:** Upload PDF, DOCX, and TXT documents.
- **Text Extraction:** Extract text from supported file formats.
- **Document Chunking:** Split extracted text into manageable chunks for retrieval.
- **Semantic Search:** Generate embeddings using Sentence Transformers.
- **Vector Retrieval:** Search document embeddings using FAISS.
- **Keyword Retrieval:** Retrieve relevant passages using BM25.
- **Retrieval Combination:** Combine semantic and keyword search candidates.
- **Cross-Encoder Reranking:** Re-rank retrieved passages based on query-document relevance.
- **Grounded Answer Generation:** Generate responses using retrieved context with OpenAI.
- **Fallback Response:** Return retrieved document content when AI generation is unavailable.
- **Source Attribution:** Identify source documents associated with retrieved content.
- **Web Interface:** Interact with the knowledge assistant through a Flask-powered UI.

---

## Architecture

```text
                 ┌──────────────────────┐
                 │       User           │
                 │ Upload / Ask Query  │
                 └──────────┬───────────┘
                            │
                            ▼
                 ┌──────────────────────┐
                 │     Flask Web App    │
                 └──────────┬───────────┘
                            │
              ┌─────────────┴─────────────┐
              ▼                           ▼
       Document Upload                User Query
              │                           │
              ▼                           ▼
       Text Extraction             Query Embedding
              │                           │
              ▼                           ▼
        Text Chunking               FAISS Search
              │                           │
              ▼                           ▼
       Chunk Embeddings             BM25 Search
              │                           │
              ▼                           ▼
         FAISS Index              Candidate Combination
                                          │
                                          ▼
                                  Cross-Encoder Reranking
                                          │
                                          ▼
                                   Relevant Context
                                          │
                                          ▼
                                LLM Answer Generation
                                          │
                              ┌───────────┴───────────┐
                              ▼                       ▼
                       Generated Answer         Fallback Context
                              │                       │
                              └───────────┬───────────┘
                                          ▼
                                   Web UI Response
```

---

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python, Flask |
| Frontend | HTML, CSS, JavaScript |
| Embeddings | Sentence Transformers |
| Embedding Model | `all-MiniLM-L6-v2` |
| Vector Search | FAISS |
| Keyword Retrieval | BM25 (`rank-bm25`) |
| Reranking | Cross-Encoder |
| Reranker Model | `cross-encoder/ms-marco-MiniLM-L-6-v2` |
| LLM | OpenAI API (`gpt-4o-mini`) |
| Database | SQLite |
| Experiment Tracking | MLflow (planned/in development) |
| Containerization | Docker (planned/in development) |

---

## Retrieval Pipeline

### 1. Document Ingestion

Users upload supported enterprise documents.

Supported formats:

- PDF
- DOCX
- TXT

### 2. Text Extraction

Text is extracted from uploaded documents using format-specific extraction libraries.

### 3. Chunking

Extracted text is divided into smaller passages to improve retrieval granularity and preserve manageable context sizes.

### 4. Embedding Generation

Chunks are converted into vector embeddings using:

`all-MiniLM-L6-v2`

Embeddings are normalized before indexing.

### 5. Semantic Retrieval

FAISS retrieves passages based on vector similarity using inner-product search on normalized embeddings.

### 6. Keyword Retrieval

BM25 retrieves passages based on keyword relevance and term frequency.

### 7. Candidate Combination

Results from semantic retrieval and keyword retrieval are combined into a candidate pool, with duplicate passages removed.

### 8. Cross-Encoder Reranking

The Cross-Encoder evaluates query-document pairs and reorders candidate passages according to relevance.

### 9. Answer Generation

Retrieved passages are passed as context to the LLM to produce grounded responses.

If LLM generation is unavailable, the system returns retrieved document content as a fallback.

---

## Project Structure

```text
enterprise_ai_assistant/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── Dockerfile
├── .env
├── .gitignore
│
├── routes/
│   ├── __init__.py
│   ├── upload_routes.py
│   ├── chat_routes.py
│   └── dashboard_routes.py
│
├── modules/
│   ├── __init__.py
│   ├── document_loader.py
│   ├── text_extractor.py
│   ├── chunking.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── hybrid_search.py
│   ├── reranker.py
│   ├── answer_generator.py
│   ├── evaluation.py
│   └── retrieval_store.py
│
├── mlflow_tracking/
│   ├── __init__.py
│   ├── experiment_tracker.py
│   └── experiments.py
│
├── database/
│   ├── __init__.py
│   ├── db.py
│   └── models.py
│
├── templates/
│   ├── index.html
│   └── dashboard.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   ├── js/
│   │   └── app.js
│   └── images/
│
├── data/
│   ├── uploads/
│   └── vector_store/
│
└── tests/
    ├── __init__.py
    ├── test_retrieval.py
    └── test_pipeline.py
```

---

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/enterprise-ai-knowledge-assistant.git

cd enterprise-ai-knowledge-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root.

```env
OPENAI_API_KEY=your_api_key_here
```

Never commit your actual API key.

### 5. Run the Application

```bash
python app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

---

## Usage

1. Launch the Flask application.
2. Upload a supported document.
3. Wait for text extraction, chunking, and embedding generation.
4. Enter a question related to the uploaded documents.
5. The retrieval pipeline searches using semantic and keyword methods.
6. Retrieved candidates are reranked using a Cross-Encoder.
7. The application returns a response with source document information.

---

## Example

**Uploaded document:** HR Employee Handbook

**Question:**

> How many paid sick leave days are employees entitled to?

**Retrieved context:**

> Employees receive 10 paid sick leave days per calendar year.

**Source:**

`HR_Employee_Handbook.txt`

---

## Current Limitations

- The vector index currently operates in memory.
- Uploaded documents and indexed vectors are not yet persisted across application restarts.
- Retrieval quality has not yet been systematically evaluated against the complete evaluation dataset.
- BM25 and vector similarity scores are combined directly and are not yet normalized.
- LLM answer generation requires a valid API key and available API credits.
- When LLM generation is unavailable, the system uses retrieved document passages as a fallback response.

---

## Future Improvements

- [ ] Improve section-aware document chunking.
- [ ] Implement retrieval evaluation using a labeled question dataset.
- [ ] Measure Precision@K, Recall