# SpecDrift Web

Next.js 15 demo site — side-by-side spec fidelity panel.

## Dev

```bash
# Terminal 1 — API (opsional, demo punya fallback statis)
cd ../api
pip install -e ../engine
uvicorn app.main:app --reload --port 8000

# Terminal 2 — Web
cd web
npm install
npm run dev
```

Buka http://localhost:3000 → klik **Run SpecDrift**.

## Deploy (Vercel)

```bash
cd web
npm exec vercel login
npm exec vercel -- --yes
```

Set root directory ke `web` jika deploy dari monorepo via dashboard Vercel.

## Env

Copy `.env.local` atau set:

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```
