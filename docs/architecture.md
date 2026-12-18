# Architecture

AI Knowledge Assistant is organized as a monorepo:

- `backend/`: FastAPI API, configuration, services, database boundary, AI provider
  boundary, and reserved RAG module boundaries.
- `frontend/`: Next.js App Router application.
- `infrastructure/`: infrastructure notes and future deployment configuration.
- `docs/`: technical and operational documentation.

## Initial boundaries

The backend separates HTTP routes, configuration, services, database access,
AI/provider contracts, and RAG components. These boundaries are prepared
without implementing document processing or generation.

The LLM provider boundary will allow implementations to be added without
coupling application services to a specific vendor. The RAG package reserves
document processing, chunking, embedding, retrieval, and generation concerns.

## Runtime

Docker Compose runs PostgreSQL, the FastAPI backend, and the Next.js frontend.
PostgreSQL data persists in a named Docker volume.

