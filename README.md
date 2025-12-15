# RAG Chatbot

A lightweight **Retrieval‑Augmented Generation (RAG)** chatbot that can **crawl web content**, **build a local knowledge base**, and **answer questions grounded in retrieved context**.

> **Repo layout (from GitHub):**  
> `crawler/`, `data/`, `kb/`, `rag/`, `.env.example`, `app.py`, `requirements.txt`, `test_crawler.py`, `test_env.py`, `test_rag.py`, `test_setup.py`

***

## Table of Contents

*   Features
*   Architecture
*   Quick Start
*   Configuration
*   Usage
*   Testing
*   Project Structure
*   Roadmap
*   Contributing
*   License

***

## Features

*   **Web crawling**: Collect pages/content to seed the knowledge base. *(see `crawler/`)*
*   **Knowledge base**: Store processed chunks/documents and embeddings for retrieval. *(see `kb/`)*
*   **RAG pipeline**: Retrieve relevant context and generate answers via an LLM. *(see `rag/`)*
*   **App entry point**: Run the chatbot locally via `app.py`.
*   **Tests included**: Sanity checks for crawler, env, RAG, and setup.

***

## Architecture

    +-----------+        +----------------+        +-----------------+        +-----------+
    |  Crawler  |  --->  |  Preprocessing |  --->  |  Vector/KB Store|  --->  |   RAG     |
    +-----------+        +----------------+        +-----------------+        +-----------+
         |                       |                          |                        |
         v                       v                          v                        v
      Raw pages           Cleaned + chunked          Embeddings + metadata     Answer generation

**Modules mapping:**

*   `crawler/` – fetch & parse content
*   `kb/` – store/load processed data (documents, embeddings)
*   `rag/` – retrieval + generation orchestration
*   `app.py` – CLI/server entry point

***

## Quick Start

### 1) Clone & set up

```bash
git clone https://github.com/adityadgoyal/RAG-chatbot.git
cd RAG-chatbot
python -m venv .venv
# Windows:
#   .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r requirements.txt
```

### 2) Configure environment

Create a `.env` in the project root (use `.env.example` as the authoritative list of variables):

```dotenv
# Example — replace with the actual variables used by the code
OPENAI_API_KEY=your_key_here
EMBEDDING_MODEL=text-embedding-3-large
VECTOR_STORE_DIR=./data/index
CRAWL_START_URL=https://example.com
```

> Check **`.env.example`** in the repo and keep this section aligned with it.

### 3) Run the app

```bash
python app.py
```

> If `app.py` starts a web server (e.g., FastAPI/Flask), document the host/port here after confirming in `app.py` (e.g., `uvicorn app:app --reload` and open `http://127.0.0.1:8000`).

***

## Configuration

Key areas to configure via `.env`:

*   **Models**
    *   Embedding model (e.g., OpenAI or Sentence Transformers)
    *   Generation model (OpenAI/Gemini/local LLM)
*   **Vector store**
    *   Path or provider (e.g., local directory, FAISS/ChromaDB)
*   **Crawler**
    *   Start URL(s), allowed domains, depth, rate limits
*   **Chunking**
    *   Document chunk size and overlap
*   **Retrieval**
    *   `top_k`, scoring method, optional re‑ranking

> Keep configuration names exact and in sync with **`.env.example`** so this README remains correct as code evolves.

***

## Usage

1.  **Crawl data**
    *   Set `CRAWL_START_URL` (and any crawl depth/filters) in `.env`.
    *   Run the crawler module or script under `crawler/`.
    *   Output should land under `data/` (raw) and/or `kb/` (processed/indexed), depending on implementation.

2.  **Build the knowledge base**
    *   Preprocess & chunk documents.
    *   Generate embeddings and persist them to the store (`kb/`).
    *   Ensure paths/models match `.env`.

3.  **Ask questions**
    *   Start the app.
    *   Query the chatbot via CLI or HTTP endpoint (depending on `app.py`).
    *   Answers should be grounded in retrieved context; include citations if implemented.

***

## Testing

The repository includes tests:

*   `test_crawler.py` – crawler behavior
*   `test_env.py` – environment variables
*   `test_rag.py` – RAG pipeline
*   `test_setup.py` – setup checks

Run:

```bash
pytest -q
```

If `pytest` is not available:

```bash
python -m unittest
```

***

## Project Structure

    RAG-chatbot/
    ├─ crawler/            # Web crawling scripts/utilities
    ├─ data/               # Raw/processed data (pages, intermediate files, indices)
    ├─ kb/                 # Knowledge base utilities/store handling
    ├─ rag/                # Retrieval + generation pipeline
    ├─ app.py              # Application entry point
    ├─ .env.example        # Example environment variables
    ├─ requirements.txt    # Python dependencies
    ├─ test_crawler.py     # Crawler tests
    ├─ test_env.py         # Env/config tests
    ├─ test_rag.py         # RAG tests
    └─ test_setup.py       # Setup/sanity tests

***

## Roadmap

*   Explicit CLI commands (e.g., `python -m crawler`, `python -m kb.index`)
*   Document environment variables and defaults (auto‑generated README section)
*   REST API (`/ask`) with source citations
*   Dockerfile + Compose for reproducible deployment
*   Evaluation scripts (answer quality, grounding)

***

## Contributing

1.  Fork the repo and create a feature branch.
2.  Run tests; add/extend tests for new features.
3.  Open a PR with a clear description and logs/screenshots where helpful.

***

## License

Add a license file (e.g., MIT) and reference it here.

***

### Maintainers

*   **Aditya Goyal** — GitHub: <https://github.com/adityadgoyal/RAG-chatbot>

***

**Notes:**  
This README is aligned to the publicly visible file/folder listing of the repository on GitHub and is ready to paste as‑is. Keep the **Configuration** section in sync with `.env.example` and adjust the **Run** instructions based on the actual `app.py` (CLI vs. server).
