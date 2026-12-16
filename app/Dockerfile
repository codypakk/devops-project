FROM python:3.14-slim

COPY --from=ghcr.io/astral-sh/uv:latest /uv /usr/local/bin/uv

WORKDIR /app

COPY pyproject.toml uv.lock .python-version README.md ./

RUN uv sync --frozen --no-dev --no-install-project

COPY . .

RUN useradd --create-home --shell /bin/bash appuser

USER appuser

EXPOSE 8000

CMD ["uv", "run", "uvicorn", "main:app", "--port", "8000", "--host", "0.0.0.0"]