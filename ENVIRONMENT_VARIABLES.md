# Environment Variables Configuration

This document outlines the environment variables required for both the backend (FastAPI) and frontend (Docusaurus) components of the AI-Native Textbook application. Proper configuration is crucial for local development and production deployment.

## Backend (FastAPI)

These variables are used by the FastAPI application for connecting to databases and services.

| Variable Name           | Description                                                        | Example (Local)                           | Example (Production - Render)                                         |
| :---------------------- | :----------------------------------------------------------------- | :---------------------------------------- | :-------------------------------------------------------------------- |
| `DATABASE_URL`          | Connection string for the PostgreSQL database (Neon).              | `postgresql://user:password@localhost:5432/rag_db` | `fromDatabase: name: rag-db-postgres, property: connectionString` (Render Internal) |
| `QDRANT_HOST`           | Hostname or IP address of the Qdrant vector database.              | `localhost`                               | `qdrant-service` (Render Internal)                                    |
| `QDRANT_PORT`           | Port number for the Qdrant vector database.                        | `6333`                                    | `6333`                                                                |
| `EMBEDDING_MODEL_NAME`  | Name of the Sentence Transformer model used for text embeddings.   | `all-MiniLM-L6-v2`                        | `all-MiniLM-L6-v2`                                                    |

**Local Development**: Create a `.env` file in the `backend/` directory and populate it with these variables.  
**Production (Render)**: Configure these variables directly in the Render service settings for your FastAPI backend. `DATABASE_URL` can be linked to a Render PostgreSQL instance.

## Frontend (Docusaurus)

These variables are used by the Docusaurus application, primarily for connecting to the backend API and configuring the site's deployment URL.

| Variable Name            | Description                                                        | Example (Local)                           | Example (Production - GitHub Pages)                                   |
| :----------------------- | :----------------------------------------------------------------- | :---------------------------------------- | :-------------------------------------------------------------------- |
| `REACT_APP_API_BASE_URL` | Base URL of the FastAPI backend API. Used by the React components. | `http://localhost:8000`                   | `https://your-backend-service.onrender.com` (Your deployed Render URL) |
| `BASE_URL` (Docusaurus Config) | The base URL for your Docusaurus site. | `/` (for local development)               | `/your-repository-name/` (for GitHub Pages, if deployed to a subpath) |
| `URL` (Docusaurus Config)    | The full production URL of your Docusaurus site.                   | `http://localhost:3000`                   | `https://your-github-username.github.io/your-repository-name/`        |

**Local Development**: For `REACT_APP_API_BASE_URL`, it can be defined in a `.env` file in the `frontend/` directory. `BASE_URL` and `URL` are typically set in `frontend/docusaurus.config.ts`.  
**Production (GitHub Pages)**:
*   `REACT_APP_API_BASE_URL` should be configured as an environment variable in your GitHub Actions workflow or hardcoded in `docusaurus.config.ts` during the build process if dynamic fetching isn't possible.
*   `BASE_URL` and `URL` are set directly in `frontend/docusaurus.config.ts` to match your GitHub Pages deployment path and domain.

---
**Important Security Note**: Never commit sensitive information (like production database passwords or API keys) directly into your repository. Use environment variables and secure configuration practices.
