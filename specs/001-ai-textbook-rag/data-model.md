# Data Model: AI-Native Textbook with RAG Chatbot

**Feature Branch**: `001-ai-textbook-rag`  
**Created**: 2025-12-06  
**Status**: Draft  
**Plan**: specs/001-ai-textbook-rag/plan.md

## Key Entities

### 1. TextbookContent

Represents a chunk of the textbook content, which will be embedded and stored for RAG.

**Attributes**:
*   `id`: (UUID/String) Unique identifier for the content chunk.
*   `chapter_id`: (String) Identifier for the chapter it belongs to.
*   `section_id`: (String) Identifier for the section it belongs to.
*   `content_text`: (Text) The actual text content of the chunk.
*   `embedding`: (Vector) The vector representation of `content_text`.
*   `source_url`: (String) URL to the original section in Docusaurus.
*   `language`: (String, e.g., 'en', 'ur') Language of the content. Default 'en'.

**Relationships**:
*   Stored in Neon (PostgreSQL) for metadata (`id`, `chapter_id`, `section_id`, `source_url`, `language`, `content_text` up to a certain length) and Qdrant for vector (`id`, `embedding`).

### 2. UserPreference (Optional, for personalization)

Stores user-specific settings, if personalization is enabled.

**Attributes**:
*   `user_id`: (String) Unique identifier for the user (may be cookie-based or authenticated).
*   `language_preference`: (String, e.g., 'en', 'ur') User's preferred language.
*   `personalization_settings`: (JSON) Key-value pairs for personalization (e.g., `difficulty_level: 'beginner'`, `preferred_topics: ['ROS2', 'Vision']`).

**Relationships**:
*   Stored in Neon (PostgreSQL).

### 3. ChatbotQuery

Records user interactions with the RAG chatbot.

**Attributes**:
*   `query_id`: (UUID) Unique identifier for the query.
*   `user_id`: (String) Identifier for the user (nullable if anonymous).
*   `query_text`: (Text) The user's original question.
*   `timestamp`: (DateTime) When the query was made.
*   `context_text`: (Text, Nullable) Selected text from the textbook used as additional context.
*   `response_id`: (UUID) Link to the corresponding ChatbotResponse.

**Relationships**:
*   Stored in Neon (PostgreSQL).
*   One-to-one relationship with ChatbotResponse.

### 4. ChatbotResponse

Stores the RAG chatbot's response to a query.

**Attributes**:
*   `response_id`: (UUID) Unique identifier for the response.
*   `query_id`: (UUID) Link to the originating ChatbotQuery.
*   `response_text`: (Text) The AI-generated answer.
*   `source_references`: (JSON Array of Strings) List of `source_url` or `section_id` from which the answer was derived.
*   `timestamp`: (DateTime) When the response was generated.

**Relationships**:
*   Stored in Neon (PostgreSQL).
*   One-to-one relationship with ChatbotQuery.
