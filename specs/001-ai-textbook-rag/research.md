# Research Findings: AI-Native Textbook with RAG Chatbot

**Feature Branch**: `001-ai-textbook-rag`  
**Created**: 2025-12-06  
**Status**: Resolved  
**Plan**: specs/001-ai-textbook-rag/plan.md

## Clarification Research

### 1. Urdu Translation Scope (FR-007)

**Research Task**: Investigate the feasibility and implications of full-text versus on-demand snippet translation for Urdu content.

**Decision**: Full-text translation (static generation).
**Rationale**: Given the Docusaurus framework, static pre-generation of full translated content is the most straightforward and free-tier friendly approach. On-demand snippet translation would require dynamic API calls and more complex frontend logic, potentially impacting performance and cost.
**Alternatives considered**: On-demand snippet translation (rejected due to complexity and free-tier constraints).

### 2. Personalized Chapter Aspects (FR-008)

**Research Task**: Explore various approaches to personalizing chapter content in Docusaurus, considering technical feasibility and impact on user experience.

**Decision**: Content filtering based on user-selected preferences (e.g., beginner/advanced, specific sub-topics).
**Rationale**: This can be implemented with Docusaurus plugins or custom React components that conditionally render content based on user settings stored locally (e.g., in localStorage) or in a simple database. Fully dynamic content generation or reordering is out of scope for a free-tier textbook.
**Alternatives considered**: Dynamic content generation, chapter reordering based on AI (rejected due to complexity, processing cost, and free-tier constraints).

## Technical Research

### 3. RAG Integration Best Practices (Qdrant, Neon, FastAPI)

**Research Task**: Identify optimal integration patterns and best practices for combining Qdrant (vector store), Neon (PostgreSQL for metadata), and FastAPI (backend API) to build a robust RAG chatbot.

**Decision**: Standard FastAPI endpoints for ingestion and querying. Qdrant for vector search, Neon (Postgres) for storing text chunks and metadata (e.g., chapter, section, source URL). Asynchronous processing for ingestion.
**Rationale**: FastAPI is robust and performant. Qdrant and Neon provide excellent free-tier options. Separating vector store and metadata storage is a common pattern for RAG, leveraging each database for its strengths.
**Alternatives considered**: Combined vector+metadata in one database (rejected as it might compromise search or relational query capabilities), other vector databases (rejected based on free-tier availability and integration complexity).

### 4. Lightweight Embedding Models for RAG

**Research Task**: Identify and evaluate lightweight, free-tier friendly embedding models suitable for RAG tasks, considering performance, accuracy, and deployment constraints.

**Decision**: Use an open-source, pre-trained sentence transformer model (e.g., `all-MiniLM-L6-v2`) for embeddings.
**Rationale**: These models are small, efficient, and provide good semantic similarity for RAG tasks. They can be run locally or on a small CPU instance within free-tier limits.
**Alternatives considered**: Larger models (rejected due to GPU/memory requirements), custom-trained models (rejected due to training cost/effort).

### 5. Free-tier Cloud Hosting for Backend Services

**Research Task**: Research and compare free-tier cloud platforms (e.g., Render, Vercel, Railway, Fly.io, Google Cloud Run) for hosting the FastAPI backend, Qdrant (if self-hosted option needed), and Neon (PostgreSQL). Focus on containerization support, scalability, and ease of deployment.

**Decision**: Docusaurus frontend on GitHub Pages. FastAPI backend on Render (or similar FaaS/PaaS with free tier for Python). Neon for PostgreSQL. Qdrant Cloud (if free tier is sufficient) or self-hosted Qdrant on Render.
**Rationale**: GitHub Pages is ideal for static Docusaurus sites. Render offers free-tier web services for Python applications. Neon provides free-tier PostgreSQL. The choice for Qdrant depends on its free-tier limits vs. self-hosting complexity.
**Alternatives considered**: Other cloud providers (evaluated but Render/Neon provide a good balance for free-tier constraints).