<!--
Sync Impact Report:
- Version change: none -> 1.0.0
- List of modified principles: none -> all new principles
- Added sections: Purpose, Scope, Key Features, Technology Stack, Constraints, Success Criteria
- Removed sections: none
- Templates requiring updates:
  - ⚠ pending: .specify/templates/plan-template.md
  - ⚠ pending: .specify/templates/spec-template.md
  - ⚠ pending: .specify/templates/tasks-template.md
- Follow-up TODOs: none
-->
# Physical AI & Humanoid Robotics Constitution

## Purpose

To create a short, clean, professional AI-Native textbook on Physical AI & Humanoid Robotics. The book must serve as a fast, simple, and high-quality learning resource built with a modern Docusaurus UI and a fully integrated free-tier RAG chatbot.

## Core Principles

### I. Simplicity
The content and architecture must be easy to understand and use. We prioritize clarity over complexity.

### II. Accuracy
All technical content must be correct, verified, and up-to-date. The RAG chatbot must provide answers that are faithful to the source material.

### III. Minimalism
We will only include features and content that are essential to the learning objectives. The design will be clean and uncluttered.

### IV. Fast Builds
The project must have a fast and efficient build process to enable rapid iteration and deployment.

### V. Free-Tier Architecture
All services and technologies used must have a robust free tier, ensuring the project is accessible to everyone without cost.

### VI. RAG Answers ONLY from Book Text
The retrieval-augmented generation chatbot is strictly forbidden from using external knowledge sources. All answers must be derived exclusively from the textbook's content.

## Scope

The textbook will consist of six short chapters:
1. Introduction to Physical AI
2. Basics of Humanoid Robotics
3. ROS 2 Fundamentals
4. Digital Twin Simulation (Gazebo + ISAAC)
5. Vision-Language-Action Systems
6. Capstone: Simple AI-Robot Pipeline

## Key Features

- **Docusaurus Textbook:** A modern, responsive, and searchable online book.
- **RAG Chatbot:** An integrated chatbot for answering questions based on the book's content.
- **Select-text -> Ask AI:** A feature allowing users to highlight text and ask the chatbot for clarification or more information.
- **Optional Urdu/Personalize features:** Potential for future expansion to include translations and personalized learning paths.

## Technology Stack

- **Frontend:** Docusaurus, React, TypeScript
- **Backend:** FastAPI (Python)
- **Database (Vector Store):** Qdrant
- **Database (Relational):** Neon (Postgres)
- **Embeddings:** Lightweight, free-tier friendly models

## Constraints

- **No Heavy GPU Usage:** The entire stack must run efficiently without requiring expensive GPU resources.
- **Minimal Embeddings:** Use of lightweight embedding models to stay within free-tier limits and ensure fast performance.

## Success Criteria

- **Build Success:** The project builds without errors.
- **Accurate Chatbot:** The chatbot provides correct and relevant answers based on the book's content.
- **Clean UI:** The user interface is modern, intuitive, and easy to navigate.
- **Smooth GitHub Pages Deployment:** The project can be easily and reliably deployed to GitHub Pages.

## Governance

This constitution is the guiding document for the project. All contributions must adhere to these principles. Amendments to the constitution require a proposal and approval from the project maintainers.

**Version**: 1.0.0 | **Ratified**: 2025-12-06 | **Last Amended**: 2025-12-06