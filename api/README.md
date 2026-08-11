# SpecDrift API

FastAPI wrapper tipis di atas engine SpecDrift.

## Setup Lokal

```bash
# Dari root repo
cd engine && python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cd ../api
pip install -e ".[dev]"

# Jalankan server
uvicorn app.main:app --reload --port 8000
```

## Endpoints

| Method | Path | Deskripsi |
|--------|------|-----------|
| GET | `/health` | Health check |
| POST | `/analyze` | Analisis sample bawaan |

### Contoh

```bash
curl http://localhost:8000/health

curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"sample": "naive-agent"}'
```

## Environment Variables

| Variable | Default | Deskripsi |
|----------|---------|-----------|
| `CORS_ORIGINS` | `http://localhost:3000,...` | Comma-separated allowed origins |

## Tests

```bash
cd api
pytest tests/ -v
```

## Deploy (Railway)

1. Buat project baru di [Railway](https://railway.app)
2. Connect repo GitHub `adindamochamad/SpecDrift`
3. Set **Root Directory** ke `/` (monorepo root)
4. Railway akan memakai `api/Dockerfile`
5. Set env `CORS_ORIGINS` ke URL Vercel production

```bash
# Deploy manual via CLI (opsional)
railway login
railway init
railway up
```

## Deploy (Fly.io)

```bash
cd api
fly launch --no-deploy
fly deploy
```
