# AI-Native Textbook on Physical AI & Humanoid Robotics

Welcome to the AI-Native Textbook project! This repository contains an AI-authored, continuously improvable technical textbook on Physical AI and Humanoid Robotics. The textbook is published using Docusaurus, augmented with a RAG-powered chatbot, and features personalized learning experiences.

## Project Overview

The AI-Native Textbook project aims to revolutionize technical education by combining:

- **AI-Authoring**: Content generated and continuously improved by AI
- **Physical AI Focus**: Specialized in embodied intelligence and humanoid robotics
- **Interactive Learning**: RAG-powered chatbot for Q&A with the textbook
- **Personalization**: Adaptive content based on user preferences and background
- **Multilingual Support**: Content translation for broader accessibility

## Table of Contents

1. [Getting Started](#getting-started)
2. [Architecture](#architecture)
3. [Development](#development)
4. [Deployment](#deployment)
5. [Contributing](#contributing)
6. [License](#license)

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 20+
- Docker (for vector database and other services)
- ROS 2 (Humble/Hawkett or Iron/Iron - for simulation examples)

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd ai-native-textbook
   ```

2. Set up the backend (FastAPI):
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Set up the frontend (Docusaurus):
   ```bash
   cd ../frontend
   npm install
   ```

4. Copy the environment file and configure your settings:
   ```bash
   cp .env.example .env
   # Edit .env with your API keys and settings
   ```

### Running Locally

#### Backend

1. From the `backend` directory, run:
   ```bash
   uvicorn src.main:app --reload
   ```

2. The backend will be available at `http://localhost:8000`

#### Frontend

1. From the `frontend` directory, run:
   ```bash
   npm start
   ```

2. The frontend will be available at `http://localhost:3000`

## Architecture

The project follows a microservices architecture with the following components:

### Backend (Python/FastAPI)

- **Authentication**: JWT-based authentication using Better Auth
- **RAG Service**: Retrieval Augmented Generation for textbook Q&A
- **Personalization**: Adaptive content based on user profiles
- **Translation**: Multilingual content support
- **Database**: PostgreSQL for user profiles and metadata
- **Vector Store**: Qdrant for text embeddings and similarity search

### Frontend (Docusaurus/React)

- **Content**: Markdown-based textbook content
- **Chat Interface**: AI assistant for interacting with textbook content
- **Personalization**: User preference management
- **Translation UI**: Language selection and content display

### Core Features

1. **RAG-Powered Chat**: Ask questions about textbook content and get AI-curated answers
2. **Adaptive Content**: Personalized chapters based on your background and preferences
3. **Multilingual Support**: Translate textbook content to different languages
4. **Simulation Examples**: ROS 2 and Isaac Sim examples for hands-on learning

## Development

### Adding New Content

1. Create new Markdown files in `frontend/docs/` following the existing structure
2. Update the sidebar configuration in `frontend/sidebars.js`
3. The content will be automatically indexed by the RAG system

### Extending the RAG System

1. Add new content to `frontend/docs/`
2. The system will automatically index new content on startup
3. To manually trigger indexing, call the appropriate backend endpoint

### Adding New Languages

1. Update the `TranslationService` in `backend/src/services/translation_service.py`
2. Add new language codes to the supported languages dictionary
3. Update technical term preservation rules as needed

## Key Technologies

- **Language/Version**: Python 3.11+, Node.js 20+
- **Frontend**: Docusaurus, React, Tailwind CSS
- **Backend**: FastAPI, uvicorn
- **AI/RAG**: Qdrant, sentence-transformers, OpenAI Whisper
- **Data**: PostgreSQL (Neon Serverless)
- **Auth**: JWT-based authentication
- **Robotics**: ROS 2 (Humble/Iron), Gazebo, NVIDIA Isaac Sim
- **Storage**: Qdrant Cloud (vector data), Neon Postgres (user profiles, metadata)
- **Testing**: Pytest (backend), Jest (frontend)

## Deployment

Detailed deployment instructions coming soon. The application is designed to be deployable on cloud platforms with separate hosting for frontend (GitHub Pages/Netlify/Vercel) and backend (AWS/Azure/GCP).

## Contributing

Contributions are welcome! Here are some ways you can contribute:

1. **Content**: Improve existing chapters or create new ones
2. **Code**: Fix bugs or add new features
3. **Documentation**: Improve documentation and examples
4. **Testing**: Report bugs or improve test coverage
5. **Translation**: Help translate content to new languages

Please read our [Contribution Guidelines](./CONTRIBUTING.md) for more information.

## License

This project is licensed under the MIT License - see the [LICENSE](./LICENSE) file for details.

## Acknowledgments

- The Docusaurus team for the excellent documentation site generator
- The FastAPI community for the powerful web framework
- The open-source robotics community for ROS 2 and related tools
- All contributors to this project

## Support

For support, please file an issue in the GitHub repository or contact the maintainers.

## Roadmap

- [ ] Enhanced personalization algorithms
- [ ] More sophisticated RAG techniques
- [ ] Additional robotics simulation environments
- [ ] Mobile application
- [ ] Offline reading capabilities
- [ ] Integration with more robotics frameworks

---
*Built with ❤️ for the future of AI-powered education*"# ai-native-book" 
