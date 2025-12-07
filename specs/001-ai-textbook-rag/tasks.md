# Tasks: AI-Native Textbook with RAG Chatbot

**Feature Branch**: `001-ai-textbook-rag`  
**Date**: 2025-12-06  
**Plan**: specs/001-ai-textbook-rag/plan.md

## Implementation Strategy

This plan follows an MVP-first approach, prioritizing core textbook reading and chatbot interaction. Tasks are organized by user story phases to enable independent development and testing. Cross-cutting concerns and optional features are addressed in later phases.

## Phase 1: Setup (Project Initialization)

- [x] T001 Initialize Git repository and create `.gitignore` if not already done.
- [x] T002 Create `backend/` and `frontend/` root directories.
- [x] T003 Create `docs/`, `blog/`, `static/` directories for Docusaurus content at project root.
- [x] T004 Create `docusaurus.config.ts` and `sidebars.ts` configuration files for Docusaurus in `frontend/`.
- [x] T005 Create initial `backend/requirements.txt` with core dependencies (FastAPI, uvicorn, pydantic, qdrant-client, psycopg2-binary, sentence-transformers).
- [x] T006 Create initial `frontend/package.json` for Docusaurus with necessary dependencies.

## Phase 2: Foundational (Blocking Prerequisites)

- [x] T007 Configure Docker Compose for local development of PostgreSQL (Neon) and Qdrant in `backend/docker-compose.yml`.
- [x] T008 [P] Initialize Docusaurus project in `frontend/`.
- [x] T009 [P] Define `backend/src/models/` Pydantic models for `TextbookContent`, `ChatbotQuery`, `ChatbotResponse`.
- [x] T010 [P] Implement database connection and session management for Neon (PostgreSQL) in `backend/src/services/db_service.py`.
- [x] T011 [P] Implement Qdrant client initialization and collection management in `backend/src/services/qdrant_service.py`.
- [x] T012 [P] Implement embedding model loading and text embedding function in `backend/src/services/embedding_service.py` using `all-MiniLM-L6-v2`.
- [x] T013 [P] Create initial FastAPI app structure in `backend/src/api/main.py`.
- [x] T014 Develop a data ingestion script `backend/data_ingestion.py` to parse Docusaurus Markdown files, chunk content, embed, and store in Neon/Qdrant.

## Phase 3: User Story 1 (Read Textbook Content)

**Goal**: Enable users to read the core textbook content via a Docusaurus UI.  
**Independent Test**: User can navigate to the hosted textbook, browse chapters, and view content.

- [x] T015 [US1] Populate `docs/` with initial 6 chapter structure as Markdown/MDX files.
- [x] T016 [US1] Configure Docusaurus `sidebars.ts` for automatic navigation based on chapter structure in `frontend/sidebars.ts`.
- [x] T017 [US1] Customize Docusaurus UI theme for clean and minimalist look in `frontend/src/css/custom.css`.

## Phase 4: User Story 2 (Interact with RAG Chatbot)

**Goal**: Allow users to ask questions about textbook content and receive accurate answers from the RAG chatbot.  
**Independent Test**: User can open chatbot, ask questions, and receive relevant, book-sourced answers.

- [x] T018 [US2] Implement RAG logic in `backend/src/services/rag_service.py` using `qdrant_service` and `embedding_service`.
- [x] T019 [P] [US2] Create API endpoint GET `/health` in `backend/src/api/main.py` as per `contracts/openapi.yaml`.
- [x] T020 [P] [US2] Create API endpoint POST `/query` in `backend/src/api/main.py` as per `contracts/openapi.yaml`.
- [x] T021 [P] [US2] Develop a React component for the chatbot UI in `frontend/src/components/Chatbot.tsx`.
- [x] T022 [P] [US2] Integrate chatbot UI component into Docusaurus layout.

## Phase 5: User Story 3 (Select Text and Ask AI)

**Goal**: Enable users to select textbook text and use it as context for chatbot queries.  
**Independent Test**: User can highlight text, trigger "Ask AI", and get contextual chatbot responses.

- [x] T023 [US3] Implement frontend JavaScript/React logic to detect selected text and pass it to chatbot component in `frontend/src/components/Chatbot.tsx`.
- [x] T024 [US3] Update `POST /query` endpoint to accept and utilize `context_text` for contextual RAG in `backend/src/services/rag_service.py`.

## Phase 6: Polish & Cross-Cutting Concerns

**Goal**: Ensure deployability, optional features, and overall system quality.

- [x] T025 Implement static Urdu translation for entire textbook content based on research decision in `docs/` (e.g., `docs/ur/chapter1.md`).
- [x] T026 Implement frontend personalization logic for chapter content filtering based on user preferences in `frontend/src/components/PersonalizationSettings.tsx`.
- [x] T027 Configure GitHub Actions for Docusaurus deployment to GitHub Pages.
- [x] T028 Set up FastAPI backend deployment on Render (or chosen free-tier platform).
- [x] T029 Set up monitoring and logging for backend services.
- [x] T030 Write comprehensive documentation for API and system architecture.

## Dependency Graph

```mermaid
graph TD
    A[Phase 1: Setup] --> B[Phase 2: Foundational]
    B --> C[Phase 3: US1 - Read Textbook Content]
    B --> D[Phase 4: US2 - Interact with RAG Chatbot]
    C & D --> E[Phase 5: US3 - Select Text and Ask AI]
    E --> F[Phase 6: Polish & Cross-Cutting Concerns]
```

## Parallel Execution Examples

- **Within Phase 2**: T008 (Docusaurus init), T009 (Pydantic models), T010 (DB connection), T011 (Qdrant client), T012 (Embedding service), T013 (FastAPI app) can be worked on in parallel.
- **Within Phase 4 (US2)**: T019 (GET /health), T020 (POST /query), T021 (Chatbot UI component) can be worked on in parallel once the RAG logic (T018) is defined.

## Independent Test Criteria per User Story

- **US1 (Read Textbook Content)**: User can navigate to the hosted textbook, browse chapters, and view content without errors.
- **US2 (Interact with RAG Chatbot)**: User can open chatbot, ask questions, and receive relevant, book-sourced answers.
- **US3 (Select Text and Ask AI)**: User can highlight text, trigger "Ask AI", and get contextual chatbot responses.

## Suggested MVP Scope

For an initial MVP, focus on completing **Phase 1, Phase 2, and Phase 3 (User Story 1 - Read Textbook Content)**. This delivers the core textbook functionality. User Story 2 (RAG Chatbot) and User Story 3 (Select Text and Ask AI) can be considered a Fast Follow.
