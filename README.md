# FastAPI Observability Dashboard Backend Scaffold

Production-quality scaffold for an observability dashboard backend supporting logs, traces, metrics, sessions, token/cost analytics, and AI agent details.

## Stack

- FastAPI with OpenAPI docs enabled at `/docs` and `/redoc`
- SQLAlchemy 2 async + Alembic for authz/config DB
- Google BigQuery repository layer for observability data
- Tyk gateway header/JWT integration hooks
- RBAC permission checks with tenant isolation
- Structured JSON logging
- OpenTelemetry FastAPI instrumentation
- Redis-ready cache abstraction
- Pytest-ready test structure

## Architecture

```text
React UI -> Tyk Gateway -> FastAPI API Layer -> Service Layer -> Repository Layer -> SQL DB / BigQuery
```

## Design patterns used

| Pattern | Usage |
|---|---|
| Repository | Isolates SQL/BigQuery access from business logic |
| Service Layer | Keeps business rules outside API routes |
| Dependency Injection | FastAPI dependencies provide DB session, user context, services |
| DTO / Schema | Pydantic models define input/output contracts |
| Policy / Guard | Centralized permission checks |
| Factory | App creation through `create_app()` |
| Unit of Work-lite | Request-scoped DB sessions |

## Run locally

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .[dev]
uvicorn app.main:app --reload
```

Open:

- Swagger: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health: http://localhost:8000/health

## Docker

```bash
docker compose up --build
```

## Migrations

```bash
alembic revision --autogenerate -m "init"
alembic upgrade head
```

## API examples

```bash
curl -H "x-tyk-user-id: demo-user" \
     -H "x-tyk-email: demo@example.com" \
     -H "x-tyk-tenant-id: tenant-a" \
     -H "x-tyk-roles: admin" \
     "http://localhost:8000/api/v1/logs?service=payments&limit=20"
```

## Production notes

1. Put FastAPI behind Tyk only. Do not expose the app directly to the internet.
2. Configure Tyk to inject trusted identity headers or validated JWT claims.
3. Enforce tenant filters in every BigQuery query.
4. Use BigQuery dry runs for expensive queries.
5. Store authz data in SQL DB and observability data in BigQuery.
6. Use Secret Manager or Vault for secrets.
7. Enable OpenTelemetry exporter for your environment.
