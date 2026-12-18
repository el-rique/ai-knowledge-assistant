# AI Knowledge Assistant

AI Knowledge Assistant is a portfolio-grade monorepo for a future
document-grounded question-answering application based on Retrieval-Augmented
Generation (RAG).

This repository initialization provides application boundaries and local
development infrastructure only. Authentication, document uploads,
embeddings, vector search, LLM calls, and the RAG pipeline are intentionally
not implemented.

## Architecture

- Backend: Python, FastAPI
- Frontend: Next.js, TypeScript
- Database: PostgreSQL
- AI: provider abstraction boundary for future LLM integrations
- RAG: reserved modular boundaries for processing, chunking, embeddings,
  retrieval, and generation
- Infrastructure: Docker and Docker Compose
- CI: GitHub Actions

See [docs/architecture.md](docs/architecture.md) for technical boundaries.

## Prerequisites

- Docker with Docker Compose
- Node.js 20+ (for frontend development outside Docker)
- Python 3.12+ (for backend development outside Docker)

## Local setup

1. Copy the environment template:

   ```text
   cp .env.example .env
   ```

2. Replace placeholder values in `.env`. Do not commit the resulting file.

3. Start the stack:

   ```text
   docker compose up --build
   ```

4. Open:

   - Frontend: http://localhost:3000
   - Backend health check: http://localhost:8000/health
   - API documentation: http://localhost:8000/docs

PostgreSQL uses the `postgres_data` named volume and is exposed on port 5432.

## Backend development

```text
cd backend
python -m pip install ".[test]"
pytest
ruff check app tests
uvicorn app.main:app --reload
```

## Frontend development

```text
cd frontend
npm install
npm run dev
npm run lint
npm run build
```

## Repository layout

```text
backend/       FastAPI application
frontend/      Next.js application
infrastructure/
docs/
.github/workflows/
```

