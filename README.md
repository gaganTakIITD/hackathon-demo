# devnedrameen — Hackathon Demo (MoDeX)

A minimal FastAPI service demonstrating the MoDeX decision-memory workflow.

## Quick start

```bash
pip install -r requirements.txt
uvicorn src.main:app --reload      # http://localhost:8000/health
pytest                              # run the test suite
```

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Liveness probe — returns `{"status":"ok","service":"devnedrameen-demo"}` |

## Architecture decisions

The following decisions are stored in shared MoDeX memory
(`github.com/devnedrameen/hackathon-demo`) and logged to BigQuery via the
Fivetran bus so every future agent session starts with this context.

### 1. Use FastAPI over Flask
> "Use FastAPI over Flask — async endpoints and OpenAPI out of the box for the demo API"

FastAPI provides native `asyncio` support and auto-generates OpenAPI/Swagger
docs without extra packages. Flask would need `flask-restx` or `flasgger` plus
async workarounds — unnecessary overhead for a demo API.

### 2. Reject SQLite for session storage
> "Reject SQLite for session storage — use BigQuery-backed MoDeX memory instead; SQLite would be a second source of truth"

Introducing SQLite alongside the BigQuery-backed MoDeX bus would split decision
memory across two stores, creating sync drift and stale-context bugs.
All session state flows through MoDeX exclusively.

### 3. Reject hardcoded API keys in repo
> "Reject hardcoded API keys in repo — all secrets via environment variables only"

Hardcoded secrets are a critical security risk (accidental public exposure, no
rotation path, fail secret-scanning CI checks). All credentials are injected
via `os.getenv` or a secrets manager — never committed to the repo.

## Rate limiting

`src/api/rate_limit.py` provides a **token-bucket** middleware stub.
Token bucket was chosen over fixed-window because it smooths burst traffic:
a fixed window resets capacity at clock boundaries, allowing clients to burst
the full quota twice in rapid succession across two windows. The token bucket
refills continuously, preventing double-bursting.

## MoDeX memory

This repo uses the MoDeX shared memory bus. At the start of every agent session
run:

```python
load_context(project_repo="github.com/devnedrameen/hackathon-demo")
```

At the end of every session run:

```python
compress_context(project_repo="github.com/devnedrameen/hackathon-demo")
```
