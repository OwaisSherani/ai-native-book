# Implementation Plan: AI-Native Textbook with RAG Chatbot

**Branch**: `001-ai-textbook-rag` | **Date**: 2025-12-06 | **Spec**: specs/001-ai-textbook-rag/spec.md
**Input**: Feature specification from `/specs/001-ai-textbook-rag/spec.md`

## Summary

To build an AI-native textbook on Physical AI & Humanoid Robotics, integrated with a free-tier RAG chatbot for contextual Q&A, delivered via a modern Docusaurus UI. The chatbot will use Qdrant and Neon with lightweight embeddings, providing answers exclusively from the book's content. Key features include text selection for AI queries, with optional Urdu translation and personalized chapters.

## Technical Context

**Language/Version**: Python 3.10+ (for FastAPI, Qdrant client, embedding models), JavaScript/TypeScript (for Docusaurus, React components)  
**Primary Dependencies**: Docusaurus, React, FastAPI, Qdrant (client/server), Neon (PostgreSQL), lightweight embedding models (e.g., Sentence Transformers, Transformers.js)  
**Storage**: Textbook content (Markdown/MDX files in Git), Vector embeddings (Qdrant), RAG chatbot metadata/user data (Neon/PostgreSQL)  
**Testing**: Jest/React Testing Library (for frontend), Pytest (for backend), Playwright/Cypress (for end-to-end Docusaurus/Chatbot integration)  
**Target Platform**: Web (Docusaurus hosted on GitHub Pages), Backend services (Containerized, deployable to free-tier cloud platforms like Render/Vercel for FastAPI, Neon, Qdrant Cloud or self-hosted)
**Project Type**: Web application (Frontend + Backend)  
**Performance Goals**: Chatbot responses < 5 seconds for 95% of queries; Docusaurus page load < 2 seconds for 90% of requests.  
**Constraints**: No heavy GPU usage, minimal embeddings, all components operate within free-tier limits for at least 1000 monthly active users.  
**Scale/Scope**: 6-chapter textbook, support for 1000 monthly active users, chatbot with RAG over entire textbook content.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

*   **I. Simplicity**: The project prioritizes clear, minimal content and architecture, aligning with the "short, clean, professional" and "minimalism" principles. (PASS)
*   **II. Accuracy**: All content and chatbot responses must be verified and accurate, aligning with the "accuracy" principle. (PASS)
*   **III. Minimalism**: Only essential features included, clean design, avoiding unnecessary complexity. (PASS)
*   **IV. Fast Builds**: Efficient Docusaurus build process, supporting the "fast builds" principle. (PASS)
*   **V. Free-Tier Architecture**: All services use robust free tiers, aligning with the "free-tier friendly" constraint and "free-tier architecture" principle. (PASS)
*   **VI. RAG Answers ONLY from Book Text**: Chatbot strictly restricted to textbook content for answers, aligning with the "RAG answers ONLY from book text" principle. (PASS)

## Project Structure

### Documentation (this feature)

```text
specs/001-ai-textbook-rag/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
backend/
├── src/
│   ├── models/           # Pydantic models for API, data schemas
│   ├── services/         # Business logic, RAG implementation, Qdrant/Neon interactions
│   └── api/              # FastAPI endpoints
└── tests/                # Pytest for backend logic

frontend/
├── src/
│   ├── components/       # React components (e.g., Chatbot UI, personalized elements)
│   ├── pages/            # Docusaurus pages (mostly markdown/MDX)
│   └── theme/            # Docusaurus theme overrides
└── tests/                # Jest/React Testing Library for frontend components

# Docusaurus specific structure:
docs/                     # Markdown/MDX files for textbook chapters
blog/                     # Optional blog content
static/                   # Static assets (images, favicon)
docusaurus.config.ts      # Docusaurus configuration
```

**Structure Decision**: The project will adopt a mono-repository structure with distinct `frontend/` and `backend/` directories to separate Docusaurus-based content and UI from the FastAPI-based RAG chatbot services. Docusaurus-specific content (docs, blog, static) will reside at the project root for seamless integration.

## Complexity Tracking
N/A - No constitution violations.