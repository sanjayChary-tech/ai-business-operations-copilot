# AI Business Operations Copilot

A production-oriented AI-powered business assistant designed to help organizations retrieve internal business information, analyze documents and generate context-aware responses using Large Language Models (LLMs) and Retrieval-Augmented Generation (RAG).

## Project Objectives

- Build a scalable and maintainable AI backend.
- Develop context-aware conversational AI.
- Enable intelligent retrieval of business documents.
- Implement persistent conversation management.
- Manage LLM token usage, costs and context windows.
- Follow production-oriented software engineering practices.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| REST API | Django REST Framework |
| Database | PostgreSQL |
| Database Driver | Psycopg |
| ORM | Django ORM |
| LLM Provider | OpenAI — planned integration |
| Vector Database | PostgreSQL + pgvector — planned |
| AI Orchestration | LangChain — planned |
| Frontend | React.js — planned |
| Background Processing | Celery and Redis — planned |
| Containerization | Docker — planned |
| Version Control | Git and GitHub |

## Current Development Status

The project is currently in the backend foundation development phase.

### Completed

- [x] Python virtual environment setup
- [x] Dependency installation
- [x] Django project initialization
- [x] Modular Django application structure
- [x] Django application registration
- [x] Django REST Framework setup
- [x] Environment-based configuration
- [x] PostgreSQL database configuration
- [x] Dedicated database user
- [x] Database connection testing
- [x] Django database migrations
- [x] Git repository initialization
- [x] Sensitive file exclusion using .gitignore
- [x] Initial local Git commit

### AI Concepts Previously Explored

The following concepts have been explored through separate Python prototypes and are awaiting integration into the Django backend.

- LLM API integration
- Message roles and conversation history
- Dynamic model selection
- Context window management
- Token counting and budgeting
- Conversation history truncation
- API response metadata
- Basic API error handling

### Upcoming Implementation

- [ ] Health check REST API
- [ ] API routing and versioning
- [ ] Automated backend testing
- [ ] OpenAI service integration
- [ ] Conversation and message models
- [ ] Persistent conversation history
- [ ] Context window management
- [ ] User authentication and authorization
- [ ] Document upload and processing
- [ ] Text chunking
- [ ] Embedding generation
- [ ] pgvector integration
- [ ] Semantic similarity search
- [ ] Retrieval-Augmented Generation pipeline
- [ ] Hallucination mitigation
- [ ] Token usage and cost monitoring
- [ ] Background task processing
- [ ] React frontend
- [ ] Docker containerization
- [ ] Production deployment and monitoring

## Planned System Architecture

    React.js Frontend
            |
    Django REST Framework
            |
    Authentication and Validation
            |
    Business Service Layer
            |
    AI and RAG Service Layer
       |             |
    OpenAI API    Django ORM
                     |
                  Psycopg
                     |
                  PostgreSQL
                  + pgvector

The project follows a backend-first modular monolith architecture with clear separation between API handling, business logic, AI services and database operations.

## Project Structure

    ai-business-operations-copilot/
    ├── .gitignore
    ├── README.md
    └── backend/
        ├── apps/
        │   ├── __init__.py
        │   └── core/
        │       ├── migrations/
        │       ├── __init__.py
        │       ├── admin.py
        │       ├── apps.py
        │       ├── models.py
        │       ├── tests.py
        │       └── views.py
        ├── config/
        │   ├── __init__.py
        │   ├── settings.py
        │   ├── urls.py
        │   ├── asgi.py
        │   └── wsgi.py
        ├── .env.example
        ├── manage.py
        └── requirements.txt

## Local Development Setup

### 1. Navigate to the backend

    cd backend

### 2. Create a virtual environment

    python -m venv .venv

### 3. Activate the virtual environment on Windows

    .\.venv\Scripts\Activate.ps1

### 4. Install dependencies

    python -m pip install -r requirements.txt

### 5. Configure environment variables

Create a .env file using .env.example as a reference.

Required configuration includes:

- DJANGO_SECRET_KEY
- DJANGO_DEBUG
- DJANGO_ALLOWED_HOSTS
- DB_NAME
- DB_USER
- DB_PASSWORD
- DB_HOST
- DB_PORT

OPENAI_API_KEY will be required during AI service integration.

Create the PostgreSQL database and application database user before applying migrations.

### 6. Verify Django configuration

    python manage.py check

### 7. Apply database migrations

    python manage.py migrate

### 8. Start the development server

    python manage.py runserver

Default development server address:

    http://127.0.0.1:8000/

## Engineering Principles

- Separation of concerns
- Modular application architecture
- Environment-based configuration
- Secure credential management
- Dependency isolation
- Database schema versioning
- Incremental implementation and verification
- Maintainable and reusable code
- Production-oriented AI integration

## Security

Sensitive information, including database passwords, Django secret keys and OpenAI API keys, must not be committed to GitHub.

Local environment files and virtual environments are excluded using .gitignore.

## Development Approach

The project is developed incrementally, combining theoretical AI concepts with practical software engineering implementation.

The primary focus is building a functional, secure and maintainable AI application rather than developing isolated demonstrations.

## Project Status

**Phase 1: Backend Foundation — In Progress**

PostgreSQL connectivity and Django database migrations have been successfully verified.

Next milestone: Health Check API, URL routing and automated backend testing.

This project is under active development and is not yet production-ready.