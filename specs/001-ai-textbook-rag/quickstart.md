# Quickstart Guide: AI-Native Textbook with RAG Chatbot

**Feature Branch**: `001-ai-textbook-rag`  
**Created**: 2025-12-06  
**Status**: Draft  
**Plan**: specs/001-ai-textbook-rag/plan.md

This guide provides instructions to set up and run the AI-Native Textbook with RAG Chatbot locally.

## Prerequisites

Ensure you have the following installed on your system:

*   **Git**: For cloning the repository.
*   **Python 3.10+**: For the FastAPI backend.
*   **Node.js LTS (>=18)**: For the Docusaurus frontend.
*   **Docker / Docker Compose**: Recommended for local Qdrant and Neon (PostgreSQL) setup.

## 1. Clone the Repository

```bash
git clone <repository_url>
cd ai_native_book
git checkout 001-ai-textbook-rag
```
*(Replace `<repository_url>` with the actual repository URL)*

## 2. Backend Setup (FastAPI, Qdrant, Neon)

### 2.1 Database Setup (Neon & Qdrant)

It is recommended to use Docker Compose for a quick local setup of Qdrant and Neon (PostgreSQL).

1.  Create a `docker-compose.yml` file in the `backend/` directory:
    ```yaml
    version: '3.8'
    services:
      postgres:
        image: 'neontech/neon:latest' # Or a standard postgres image
        ports:
          - "5432:5432"
        environment:
          POSTGRES_DB: rag_db
          POSTGRES_USER: user
          POSTGRES_PASSWORD: password
        volumes:
          - postgres_data:/var/lib/postgresql/data

      qdrant:
        image: qdrant/qdrant:latest
        ports:
          - "6333:6333" # REST API
          - "6334:6334" # gRPC
        volumes:
          - qdrant_data:/qdrant/storage

    volumes:
      postgres_data:
      qdrant_data:
    ```
    *(Note: Replace `neontech/neon:latest` with a standard `postgres:latest` if Neon's Docker image is not directly available or preferred for local. Adjust environment variables as needed.)*

2.  Start the databases:
    ```bash
    cd backend
    docker-compose up -d
    ```

### 2.2 FastAPI Backend

1.  Navigate to the `backend/` directory:
    ```bash
    cd backend
    ```
2.  Create and activate a Python virtual environment:
    ```bash
    python -m venv venv
    ./venv/Scripts/activate # On Windows
    # source venv/bin/activate # On macOS/Linux
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt # (A requirements.txt file needs to be created)
    ```
4.  Configure environment variables (create a `.env` file in `backend/`):
    ```
    DATABASE_URL="postgresql://user:password@localhost:5432/rag_db"
    QDRANT_HOST="localhost"
    QDRANT_PORT="6333"
    EMBEDDING_MODEL_NAME="all-MiniLM-L6-v2" # Example
    ```
5.  Run database migrations and data ingestion (scripts to be developed):
    ```bash
    # python db_init.py (Example script to initialize schema)
    # python data_ingestion.py --source ../docs (Example script to embed textbook content into Qdrant)
    ```
6.  Start the FastAPI application:
    ```bash
    uvicorn main:app --reload
    ```
    The backend API will be available at `http://127.0.0.1:8000`.

## 3. Frontend Setup (Docusaurus)

1.  Navigate to the `frontend/` directory (or project root if Docusaurus is at root):
    ```bash
    cd frontend # or cd .. if docusaurus is at the root
    ```
2.  Install Node.js dependencies:
    ```bash
    npm install
    # or yarn install
    ```
3.  Start the Docusaurus development server:
    ```bash
    npm run start
    # or yarn start
    ```
    The Docusaurus site will be available at `http://localhost:3000`.

## 4. Running the Application

Once both the backend (FastAPI) and frontend (Docusaurus) are running, you can access the textbook and interact with the RAG chatbot via your web browser at `http://localhost:3000`. Ensure your backend's API URL is correctly configured in the Docusaurus frontend for chatbot communication.
