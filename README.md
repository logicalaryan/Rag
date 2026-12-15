# Production Agentic RAG System

Enterprise-grade autonomous Retrieval-Augmented Generation (RAG) platform built with **FastAPI**, **Gemini 3.5 Flash-Lite**, **Hybrid Retrieval (Dense Vectors + BM25)**, **FlashRank Cross-Encoder Reranking**, and **Self-Reflecting Critic Guardrails**.

<<<<<<< HEAD

## Tech Stack

## =======

## Architecture Overview

> > > > > > > 9d2bc9e (langfuse removal)

- **Language:** Python 3.11
- **API:** FastAPI, Uvicorn, and Server-Sent Events with `sse-starlette`
- **AI:** Google Gemini through the Google GenAI SDK
- **Retrieval:** ChromaDB, BM25 with `rank-bm25`, and FlashRank
- **Document processing:** `pypdf`, `pdfplumber`, BeautifulSoup, and `python-multipart`
- **Data and messaging:** PostgreSQL with SQLAlchemy and asyncpg, Redis, and Celery
- **Observability:** OpenTelemetry and Prometheus
- **Testing:** pytest, pytest-asyncio, and HTTPX
- **Deployment:** Docker and Docker Compose

## 🏗️ System Architecture

This project follows a modular, multi-agent RAG architecture built with **FastAPI, React, ChromaDB, BM25, PostgreSQL, and Gemini**. It separates API handling, retrieval, agent orchestration, document indexing, persistence, and frontend responsibilities.

### 1. Architecture Overview

```mermaid
flowchart TB
    U["User"] --> FE["React Frontend<br/>Vite"]
    FE --> API["FastAPI Application<br/>main.py"]

    API --> GW["API Gateway<br/>Routers & API Key Dependency"]

    GW --> CHAT["Chat Endpoint<br/>SSE Streaming"]
    GW --> DOC["Document Endpoints<br/>Upload, Delete & Index Sync"]
    GW --> HEALTH["Health Endpoints<br/>Liveness & Readiness"]

    CHAT --> ORCH["Async Agent Orchestrator<br/>Pipeline State Machine"]

    ORCH --> ROUTER["Router Agent<br/>Intent Classification & Query Reformulation"]

    ROUTER --> LOCAL["Hybrid Local Retrieval"]
    ROUTER --> WEB["Web Search Tool"]

    subgraph RETRIEVAL["Retrieval Layer"]
        LOCAL --> DENSE["Dense Retrieval<br/>ChromaDB"]
        LOCAL --> SPARSE["Sparse Retrieval<br/>BM25"]
        DENSE --> RERANK["FlashRank Reranking"]
        SPARSE --> RERANK
    end

    WEB --> PRIVACY["Privacy Redaction"]
    PRIVACY --> GEMINI["Gemini Google Search Grounding"]

    RERANK --> SYN["Synthesizer Agent<br/>Grounded Answers & Citations"]
    GEMINI --> SYN

    SYN --> CRITIC["Critic Agent<br/>Factuality & Hallucination Evaluation"]
    CRITIC --> ORCH

    ORCH --> STREAM["SSE Response Stream"]
    STREAM --> FE

    subgraph SHARED["Shared Infrastructure"]
        LLM["LLM Gateway<br/>RPM Throttling, Deduplication & Cache"]
        PRIV["Privacy Module<br/>PII, Secret & Log Sanitization"]
    end

    ROUTER -.-> LLM
    SYN -.-> LLM
    CRITIC -.-> LLM
    ORCH -.-> PRIV

    subgraph DATA["Persistence & Indexing Layer"]
        CHUNK["Structure-Aware Chunking<br/>Semantic Chunking"]
        VECTOR["Vector Store<br/>ChromaDB / pgvector"]
        MODELS["Pydantic Models<br/>Metadata Contracts"]
        POSTGRES["Neon PostgreSQL<br/>Async Connection Pool"]
    end

    DOC --> CHUNK
    CHUNK --> VECTOR
    VECTOR --> DENSE
    ORCH --> POSTGRES
    DOC --> MODELS
    VECTOR --> MODELS

    subgraph DEPLOY["Deployment"]
        DOCKER["Dockerfile"]
        COMPOSE["Docker Compose"]
        REQS["Production Requirements"]
    end
```

### 2. Project Directory Structure

```text
production/
│
├── app/
<<<<<<< HEAD
│   │
│   ├── main.py
│   │   # FastAPI entrypoint, application lifespan,
│   │   # CORS configuration and SSE streaming
│   │
│   ├── config.py
│   │   # Centralized configuration using Pydantic BaseSettings
│   │
│   ├── api/
│   │   └── v1/
│   │       │
│   │       ├── endpoints/
│   │       │   ├── chat.py
│   │       │   │   # SSE-based chat streaming endpoint
│   │       │   │
│   │       │   ├── documents.py
│   │       │   │   # Document upload, admin-gated deletion
│   │       │   │   # and index synchronization
│   │       │   │
│   │       │   └── health.py
│   │       │       # Container readiness and liveness probes
│   │       │
│   │       └── routers.py
│   │           # API route aggregation and API key dependency
│   │
│   ├── core/
│   │   │
│   │   ├── agents/
│   │   │   ├── router.py
│   │   │   │   # Intent classification and query reformulation
│   │   │   │
│   │   │   ├── synthesizer.py
│   │   │   │   # Grounded response generation and citation tracking
│   │   │   │
│   │   │   ├── critic.py
│   │   │   │   # Factuality evaluation and hallucination detection
│   │   │   │
│   │   │   └── orchestrator.py
│   │   │       # Async pipeline state machine and concurrent dispatcher
│   │   │
│   │   ├── tools/
│   │   │   ├── local_retriever.py
│   │   │   │   # Hybrid dense and sparse retrieval
│   │   │   │   # ChromaDB + BM25 + FlashRank
│   │   │   │
│   │   │   └── web_search.py
│   │   │       # Gemini Google Search Grounding
│   │   │       # with privacy redaction
│   │   │
│   │   ├── indexing/
│   │   │   └── chunkers.py
│   │   │       # Structure-aware document parsing
│   │   │       # and semantic chunking
│   │   │
│   │   ├── llm_gateway.py
│   │   │   # RPM throttling, single-flight deduplication
│   │   │   # and in-memory caching
│   │   │
│   │   └── privacy.py
│   │       # PII and secret redaction, log sanitization
│   │
│   └── db/
│       ├── models.py
│       │   # Pydantic schemas and metadata contracts
│       │
│       ├── postgres.py
│       │   # Neon PostgreSQL async connection pool
│       │   # for conversation turn history
│       │
│       └── vector_store.py
│           # Dense vector collection interface
│           # supporting ChromaDB / pgvector
│
├── frontend/
│   └── src/
│       # Vite + React real-time client
│       # SSE reader, dynamic citation badges
│       # and document manager
│
├── Dockerfile
│   # Production container image
│
├── docker-compose.yml
│   # Local multi-container orchestration
│
└── requirements.txt
    # Minimized production dependencies
```

### 3. Request Lifecycle

1. **User Query:** The React frontend sends a chat request to the FastAPI backend.
2. **API Gateway:** The request passes through API routing and API key validation.
3. **Agent Orchestration:** The orchestrator manages the asynchronous RAG pipeline.
4. **Query Routing:** The router agent classifies the user's intent and reformulates the query when required.
5. **Retrieval:** The system retrieves relevant context through hybrid local retrieval (ChromaDB + BM25 + FlashRank) and/or web search.
6. **Response Synthesis:** The synthesizer generates a grounded answer and tracks its citations.
7. **Response Evaluation:** The critic evaluates factuality and potential hallucinations.
8. **Streaming:** The orchestrator returns the response to the frontend through Server-Sent Events (SSE).

### 4. Document Indexing Lifecycle

```mermaid
flowchart LR
    A["Document Upload"] --> B["Document Endpoint"]
    B --> C["Structure-Aware Parsing"]
    C --> D["Semantic Chunking"]
    D --> E["Embedding Generation"]
    E --> F["Vector Store"]
    F --> G["Dense Retrieval"]

    F --> H["Index Synchronization"]
```

### 5. Infrastructure and Supporting Components

| Component       | Responsibility                                 |
| --------------- | ---------------------------------------------- |
| FastAPI         | REST API and SSE communication                 |
| React + Vite    | Real-time frontend interface                   |
| ChromaDB        | Dense vector storage and retrieval             |
| BM25            | Sparse keyword-based retrieval                 |
| FlashRank       | Retrieval result reranking                     |
| Gemini          | LLM inference and Google Search Grounding      |
| Neon PostgreSQL | Persistent conversation turn history           |
| Pydantic        | Configuration, validation and metadata schemas |
| Docker          | Containerization and local orchestration       |

## Quick Start (Docker)

### 1. Clone the repository

=======
│ ├── main.py # FastAPI entrypoint, lifespan, CORS, and SSE streaming
│ ├── config.py # Pydantic BaseSettings (centralized configuration)
│ ├── api/v1/ # REST & SSE API Gateway
│ │ ├── endpoints/
│ │ │ ├── chat.py # Server-Sent Events (SSE) chat stream
│ │ │ ├── documents.py # File upload, deletion (Admin-gated), and index sync
│ │ │ └── health.py # Container readiness & liveness probes
│ │ └── routers.py # Aggregated routing & API key dependency
│ ├── core/ # Multi-Agent RAG Engine
│ │ ├── agents/
│ │ │ ├── router.py # Intent classification & query reformulation
│ │ │ ├── synthesizer.py # Grounded response synthesis with strict citation tracking
│ │ │ ├── critic.py # Self-reflective factuality & hallucination evaluator
│ │ │ └── orchestrator.py # Async pipeline state machine & concurrent dispatcher
│ │ ├── tools/
│ │ │ ├── local_retriever.py # Hybrid Dense (ChromaDB) + Sparse (BM25) + FlashRank
│ │ │ └── web_search.py # Live Gemini Google Search Grounding with privacy redaction
│ │ ├── indexing/
│ │ │ └── chunkers.py # Structure-aware document parser and semantic chunking
│ │ ├── llm_gateway.py # RPM throttle, single-flight deduplication & in-memory cache
│ │ └── privacy.py # PII, secret redaction, and log sanitization
│ └── db/ # Persistence Layer
│ ├── models.py # Pydantic schemas and metadata contracts
│ ├── postgres.py # Neon Postgres async connection pool for turn history
│ └── vector_store.py # Dense vector collection interface (ChromaDB/pgvector)
├── frontend/ # Vite + React Real-Time Client
│ └── src/ # SSE reader, dynamic citation badges, document manager
├── Dockerfile # Production container image
├── docker-compose.yml # Local orchestration cluster
└── requirements.txt # Minimized production dependencies

````

---

## System Flowcharts & Pipeline Deep-Dives

### 1. Ingestion Pipeline
Processes raw unstructured documents into secure, deduplicated, dual-indexed chunks.

```mermaid
flowchart TD
    A[Upload File: PDF / TXT / MD] --> B[FastAPI Document Endpoint]
    B --> C{Size <= 20MB & Valid Ext?}
    C -- No --> ERR[400 / 413 Exception]
    C -- Yes --> D[DocumentParser: PyPDF / Text Extractor]
    D --> E[StructureAwareChunker: Windowing & Page Tagging]
    E --> F[PrivacyGuard: Regex Secret Redaction & Sanitization]
    F --> G[Generate Dense Embeddings: Gemini Embedding-001]
    F --> H[Update BM25 Lexical In-Memory Corpus]
    G --> I[Upsert to Vector Store: ChromaDB / pgvector with Metadata]
    H --> J[Invalidate Retriever Cache]
    I --> J
    J --> K[Ingestion Complete: 200 OK]
````

---

### 2. Query & Agent Dispatch Pipeline

Incoming user queries pass through security checks, rate limiters, fast-path bypasses, and an intent routing agent.

```mermaid
flowchart TD
    U[Client Question via SSE] --> M[API Key & CORS Guard]
    M --> R[Rate Limiter: GeminiGateway 12 RPM / Client Throttle]
    R --> Cache{Response Cache Hit?}
    Cache -- Yes --> StreamC[Stream Cached Response directly]
    Cache -- No --> FP{Regex Fast-Path Match?<br/>Greetings / Math / System}
    FP -- Yes --> Direct[Direct Synthesizer Bypass: Zero LLM Cost]
    FP -- No --> Router[Router Agent: Gemini 3.5 Flash-Lite]
    Router --> IntentDecision{Intent Classification}
    IntentDecision -- direct_answer --> Direct
    IntentDecision -- search_local --> LocalRet[Execute Local Hybrid Search]
    IntentDecision -- search_web --> WebRet[Execute Google Search Grounding]
    IntentDecision -- both --> ParallelRet[asyncio.gather: Parallel Local + Web Search]
```

---

### 3. Retrieval & Self-Reflection Pipeline

Hybrid candidates are combined, cross-encoder reranked, drafted, and verified by the Critic agent before delivery.

```mermaid
flowchart TD
    subgraph Retrieval Layer
        BM25[BM25 Exact Lexical Search] & Chroma[ChromaDB Dense Cosine Search] --> Fusion[Reciprocal Rank Fusion / Deduplication]
        Fusion --> FlashRank[FlashRank ONNX Cross-Encoder: Top-K Selection]
    end

    subgraph Generation & Guardrails
        FlashRank --> Synthesizer[Synthesizer: Draft Answer + Strict Page Citations]
        Synthesizer --> Critic[Critic Reflection Agent]
        Critic --> Decision{Hallucinations or<br/>Ungrounded Claims?}
        Decision -- "Pass" --> SSE[FastAPI SSE Stream to Client]
        Decision -- "Fail & Retries Left" --> Refine[Refine Query & Fetch Missing Context]
        Refine --> Synthesizer
        Decision -- "Fail & No Retries" --> Fallback[Attach Grounding Disclaimer & Stream]
    end
```

---

## Key Differentiators

| Capability                    | Standard RAG                                | Our Production Agentic RAG                                                                     |
| :---------------------------- | :------------------------------------------ | :--------------------------------------------------------------------------------------------- |
| **Search Mechanism**          | Pure vector distance                        | **Hybrid:** Dense semantic search + BM25 keyword matching                                      |
| **Reranking**                 | None or expensive cloud API                 | **Local FlashRank ONNX** cross-encoder running locally on CPU                                  |
| **Real-time Web Search**      | Not supported or slow sequential DuckDuckGo | **Gemini Google Search Grounding** executed in parallel with local search via `asyncio.gather` |
| **Cost Optimization**         | Every message triggers LLM                  | **Fast-path regex + response caching** bypasses LLMs on ~40% of queries                        |
| **Reliability & Rate Limits** | Crashes on 429 quota exhaustion             | **GeminiGateway** with token buckets, single-flight deduplication, and retry backoff           |
| **Quality Control**           | Unchecked output                            | **Self-reflective Critic agent** evaluates factual groundedness against context                |

---

## Quick Start

### 1. Environment Configuration

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY="your-google-gemini-key"
DATABASE_URL="postgresql+asyncpg://user:pass@ep-host.neon.tech/neondb?ssl=require"
ADMIN_DELETE_PIN="your-secure-admin-pin"
```

### 2. Run with Docker Compose

> > > > > > > 9d2bc9e (langfuse removal)

```bash
git clone https://github.com/logicalaryan/Rag.git
cd Rag
```

<<<<<<< HEAD

### 2. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

### 3. Build and run the services

```bash
docker compose up --build
```

The API is available at `http://localhost:8000`.

To stop the services:

```bash
docker compose down
```

## Run Locally

Python 3.11 or later is recommended.

```bash
git clone https://github.com/logicalaryan/Rag.git
cd Rag
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
export GEMINI_API_KEY=your_gemini_api_key
uvicorn app.main:app --reload
```

# The local API is available at `http://localhost:8000`.

- **Frontend:** `http://localhost:3000`
- **FastAPI Docs:** `http://localhost:8000/docs`
- **Health Probe:** `http://localhost:8000/api/v1/health`

### 3. Local Development (Without Docker)

**Backend:**

```bash
cd production
pip install -r requirements.txt
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

**Frontend:**

```bash
cd production/frontend
npm install
npm run dev
```

---

## API Reference

### 1. Chat Stream

- **`POST /api/v1/chat`**
- **Headers:** `X-API-Key: <token>`
- **Body:**
  ```json
  {
    "message": "What is the policy on leave?",
    "session_id": "session_123",
    "allow_web_search": true
  }
  ```
- **Response:** `text/event-stream` returning real-time status steps, token-by-token streaming, and citation metadata.

### 2. Document Management

- **`GET /api/v1/documents`**: List all indexed files, chunk counts, and storage status.
- **`POST /api/v1/documents/upload`**: Upload and index `.pdf`, `.txt`, or `.md` files.
- **`DELETE /api/v1/documents/{filename}`**: Protected document deletion. Requires header `X-Admin-Pin: <pin>`.
  > > > > > > > 9d2bc9e (langfuse removal)
