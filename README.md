# MicroLLM

> v0.1.0 - Walking Skeleton

Lightweight LLM Gateway with Budget Enforcement.

## Quick Start

```bash
# Run with Docker Compose
docker compose up

# Access endpoints
curl http://localhost:8000/health
curl http://localhost:8000/
curl http://localhost:8000/docs
```

## Development

```bash
# Install dependencies
pip install uv
uv sync

# Run tests
uv run pytest

# Run locally
uv run uvicorn microllm.app.main:app --reload
```

## License

Apache License 2.0
