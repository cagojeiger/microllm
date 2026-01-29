FROM python:3.13-slim

WORKDIR /app

# Install curl for healthcheck
RUN apt-get update && apt-get install -y --no-install-recommends curl && rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/uv

# Copy dependency files
COPY pyproject.toml ./
RUN uv sync --frozen --no-install-project || uv sync --no-install-project

# Copy source code
COPY src/microllm ./microllm

# Install project
RUN uv sync --frozen || uv sync

# Expose port
EXPOSE 8000

# Run application
CMD ["uv", "run", "uvicorn", "microllm.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
