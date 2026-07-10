# FastAPI Production Scaffold — Exact Recommended Structure

This version follows the previously recommended production structure.

## Project structure

```text
app/
├── api/
│   ├── dependencies/
│   │   ├── authentication.py
│   │   └── authorization.py
│   ├── routes/
│   │   ├── auth.py
│   │   ├── users.py
│   │   ├── logs.py
│   │   └── health.py
│   ├── error_handlers.py
│   ├── error_responses.py
│   ├── schemas.py
│   └── router.py
├── core/
│   ├── error_codes.py
│   ├── exceptions.py
│   ├── logging.py
│   ├── telemetry.py
│   ├── security.py
│   └── config.py
├── domain/
│   ├── exceptions.py
│   ├── models/
│   │   ├── user.py
│   │   ├── log_entry.py
│   │   └── role.py
│   ├── repositories/
│   │   ├── user_repository.py
│   │   └── log_repository.py
│   └── services/
│       ├── auth_service.py
│       ├── user_service.py
│       └── log_service.py
├── infrastructure/
│   ├── database/
│   │   ├── exceptions.py
│   │   ├── models.py
│   │   ├── session.py
│   │   └── repositories/
│   │       ├── postgres_user_repository.py
│   │       ├── bigquery_log_repository.py
│   │       ├── in_memory_user_repository.py
│   │       └── in_memory_log_repository.py
│   ├── http/
│   │   ├── clients/
│   │   │   └── base_client.py
│   │   └── exceptions.py
│   ├── messaging/
│   │   └── publisher.py
│   ├── cache/
│   │   └── cache.py
│   └── container.py
├── middleware/
│   ├── request_context.py
│   ├── access_log.py
│   └── security_headers.py
└── main.py
```

## APIs

| Endpoint | Purpose | Permission |
|---|---|---|
| `GET /api/v1/users/me` | Current authenticated user | `user:read:self` |
| `POST /api/v1/logs` | Create a log | `log:create` |
| `GET /api/v1/logs` | Search/list logs | `log:read` |
| `GET /api/v1/health/live` | Liveness | Public |
| `GET /api/v1/health/ready` | Readiness | Public |

## Authentication

Authentication is delegated to the Tyk gateway. The application expects Tyk to validate
the external credential and forward the authenticated identity with trusted headers:

| Header | Purpose | Required |
|---|---|---|
| `X-Authenticated-User` | Registered username | yes |
| `X-Authenticated-User-Id` | Registered user UUID | no |
| `X-Authenticated-User-Roles` | Comma-separated roles | no |

Header names can be overridden with `GATEWAY_USER_HEADER`,
`GATEWAY_USER_ID_HEADER`, and `GATEWAY_USER_ROLES_HEADER`.

## Persistence

- PostgreSQL stores users, password hashes, status, and roles.
- BigQuery stores logs.
- In-memory repositories are selected when a database is disabled.
- With `DEPENDENCY_STARTUP_POLICY=fail_open`, unavailable databases fall back to memory.
- With `fail_closed`, startup fails.

## Local run

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload
```

Windows activation:

```powershell
.venv\Scripts\activate
```

Open `http://localhost:8000/docs`.

## Mock users

| Username | Password | Role |
|---|---|---|
| `admin` | `AdminPass123!` | admin |
| `auditor` | `AuditorPass123!` | auditor |
| `user` | `UserPass123!` | user |

## RBAC

| Role | Permissions |
|---|---|
| admin | all |
| auditor | `log:read`, `user:read:self` |
| user | `log:create`, `user:read:self` |

## Test

```bash
pytest -q --cov=app
```

## Important production extensions

The scaffold includes explicit extension points for HTTP clients, messaging, and cache.
Before production, add:

- Alembic migrations
- Tyk upstream header allow-listing and spoofing protection
- Redis idempotency and rate limiting
- Pub/Sub buffering for high-volume logs
- circuit breakers and retry budgets
- secret manager integration
- Terraform for BigQuery and IAM
- OTLP TLS and authentication
- audit logging and PII redaction
- real PostgreSQL and BigQuery integration tests
