FROM python:3.11-slim

WORKDIR /app

# Salin engine, API, dan sample fixtures
COPY engine/ /app/engine/
COPY api/ /app/api/
COPY samples/ /app/samples/

# Install engine lalu API
RUN pip install --no-cache-dir /app/engine && \
    pip install --no-cache-dir /app/api

WORKDIR /app/api

ENV PYTHONUNBUFFERED=1
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
