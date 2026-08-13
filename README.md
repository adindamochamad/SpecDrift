# SpecDrift

**The spec fidelity guard for agentic development.**

> What happens when your agent ships code that passes every test — but doesn't match the spec you approved?

Built for the [Ready, Spec, Ship Hackathon](https://codingagents.fyi/hackathon/kiro/) sponsored by Kiro.

---

## The Problem

Agentic coding tools can produce code that:

- Passes all unit tests ✓
- Builds successfully ✓
- **Does not implement what the approved spec says** ✗

Traditional CI only checks *"does it break?"* — not *"does it match what we agreed to build?"*

SpecDrift closes that gap.

---

## What SpecDrift Does

1. **Parses** your approved specification (`.kiro/specs/`, markdown requirements)
2. **Scans** the actual codebase for implementation evidence
3. **Reports** divergences with a **Spec Fidelity Score** (0–100%)

```
Tests: 12/12 PASS  |  Spec Fidelity: 61%  |  3 CRITICAL drifts
```

---

## Live Demo

| | URL |
|---|---|
| **Website** | https://web-flax-xi-10.vercel.app |
| **GitHub** | https://github.com/adindamochamad/SpecDrift |
| **API (local)** | `http://localhost:8000` — see [API docs](#api-documentation) |

The production website includes a built-in fallback to the golden report when the API is not deployed — judges can try the demo without any setup.

### Quick Try (Local)

```bash
git clone https://github.com/adindamochamad/SpecDrift
cd SpecDrift

# One-command demo (recommended for judges)
./scripts/demo.sh

# Or step-by-step:
cd engine
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
cd ../api && pip install -e ".[dev]"

# Run analysis on sample repo
specdrift analyze \
  --spec ../samples/approved-spec/requirements.md \
  --repo ../samples/naive-agent-repo

# Start API server
uvicorn app.main:app --reload --port 8000
# Open http://localhost:8000/docs for interactive API docs
```

**Expected CLI output:**

```
Spec Fidelity: 61%
Drifts found: 3 critical
Exit code: 1 (drifts detected)
```

---

## How Kiro Was Used

This project was built end-to-end using **Kiro** spec-driven development — a meta-demonstration of the hackathon theme: **Ready → Spec → Ship**.

### Workflow Summary

| Phase | Kiro Feature | What We Did | Result |
|-------|-------------|-------------|--------|
| **Ready** | Spec files | Wrote 10 requirements in `.kiro/specs/specdrift-mvp.md` before any code | Zero wasted implementation |
| **Build** | Spec-to-code | Kiro generated parser, scanner, differ from spec | ~70% of engine code |
| **Test** | Agent hooks | Pre-commit hook runs `specdrift analyze --self` | Drift caught at commit time |
| **Conventions** | Steering | `.kiro/steering/product.md` enforces Indonesian vars, pytest rules | Consistent code quality |
| **Ship** | Inline coding | Next.js demo site + API polish | Live at [web-flax-xi-10.vercel.app](https://web-flax-xi-10.vercel.app) |

### Kiro Directory Structure

```
.kiro/
├── specs/specdrift-mvp.md    # 10 engine requirements (source of truth)
├── steering/product.md       # Coding conventions for Kiro
└── hooks/pre-commit.md       # Self-analysis hook (threshold ≥ 80%)
```

### Dogfooding

SpecDrift analyzes its own repository against its own spec:

```bash
specdrift analyze --self
# Spec Fidelity: 100% — Requirements: 8/8 matched, 0 drifts
```

During development, fidelity improved from 87% → 94% → **100%** as drifts were found and fixed — proving the spec-driven loop works.

### Screenshots & Full Workflow

See [docs/05-KIRO-WORKFLOW.md](./docs/05-KIRO-WORKFLOW.md) for the complete workflow with 11 screenshots in `docs/assets/`.

![Dogfooding — 100% fidelity](./docs/assets/kiro-10-dogfooding.png)

---

## Architecture

![SpecDrift System Architecture](./docs/assets/architecture.png)

| Layer | Tech | Role |
|-------|------|------|
| **Engine** | Python 3.11+ | Parse spec, scan codebase, detect drift, score fidelity |
| **API** | FastAPI | Thin HTTP wrapper — `POST /analyze`, `GET /health` |
| **Web** | Next.js 15 | Interactive side-by-side demo for judges |

Full details: [docs/04-ARCHITECTURE.md](./docs/04-ARCHITECTURE.md)

---

## API Documentation

When the API server is running locally:

| Resource | URL |
|----------|-----|
| **Swagger UI** | http://localhost:8000/docs |
| **ReDoc** | http://localhost:8000/redoc |
| **OpenAPI JSON** | http://localhost:8000/openapi.json |

### Example Request

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"sample": "naive-agent"}'
```

### Example Response (abbreviated)

```json
{
  "fidelity_score": 61,
  "requirements_checked": 4,
  "requirements_matched": 1,
  "metode": "pattern_v1",
  "duration_ms": 12,
  "drifts": [
    {
      "requirement_id": "REQ-001",
      "severity": "critical",
      "spec_mengatakan": "Authentication MUST use JWT tokens",
      "kode_menunjukkan": "Session-based auth detected",
      "confidence": 0.92,
      "berkas_terkait": ["auth/session.py"]
    }
  ]
}
```

---

## Project Structure

```
SpecDrift/
├── engine/          # Python CLI + core logic
├── api/             # FastAPI REST wrapper
├── web/             # Next.js demo website
├── samples/         # Demo fixtures (naive agent repo + spec)
├── .kiro/           # Kiro specs & steering (required by hackathon)
├── docs/            # Strategy & documentation
└── scripts/
    ├── demo.sh                      # One-command judge demo
    ├── cek-produksi.sh              # Production smoke test
    └── generate-architecture-diagram.py
```

---

## Testing Instructions (For Judges)

### Prerequisites

- Python 3.11+
- Node.js 20+ (for web demo only — optional)
- `curl` (for production checks)

### One-Command Demo (Recommended)

```bash
./scripts/demo.sh
```

Runs engine + API tests, CLI analysis (Mode B), self-analysis (Mode C), and checks production web (Mode A). Takes ~30 seconds on a fresh clone.

```bash
./scripts/cek-produksi.sh   # Production smoke test + PageSpeed
```

### Test 1: CLI Analysis

```bash
cd engine
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest tests/ -v

specdrift analyze \
  --spec ../samples/approved-spec/requirements.md \
  --repo ../samples/naive-agent-repo \
  --format json
```

**Expected:** JSON with `fidelity_score: 61`, `drifts` array with 3 items, exit code `1`.

### Test 2: Self-Analysis (Dogfooding)

```bash
specdrift analyze --self
```

**Expected:** Fidelity score 100%, exit code `0`, 8/8 requirements matched.

### Test 3: Web Demo

```bash
cd web && npm install && npm run dev
# Open http://localhost:3000
# Click "Run SpecDrift" on the demo panel
```

**Expected:** Side-by-side view showing spec vs code vs drift report within 3 seconds. Production URL works without local setup: https://web-flax-xi-10.vercel.app

### Test 4: API

```bash
cd api
source ../engine/.venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload --port 8000

# In another terminal:
curl http://localhost:8000/health
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"sample": "naive-agent"}'
```

**Expected:** Health returns `{"status":"ok"}`, analyze returns fidelity 61% in < 500ms. Interactive docs at http://localhost:8000/docs

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `python3: command not found` | Install Python 3.11+ (`brew install python@3.12`) |
| `specdrift: command not found` | Activate venv: `source engine/.venv/bin/activate` then `pip install -e engine/.[dev]` |
| `pytest` fails on import | Run from `engine/` with venv active, or use `./scripts/demo.sh` which sets up venv automatically |
| Web demo shows loading forever | API not required — production site falls back to golden report. For local API, set `NEXT_PUBLIC_API_URL=http://localhost:8000` |
| `curl` to API fails | Start server: `cd api && uvicorn app.main:app --reload --port 8000` |
| Self-analysis < 85% | Run from repo root; ensure `.kiro/specs/specdrift-mvp.md` exists |

---

## Scalability & Roadmap

SpecDrift is designed to grow from a local CLI tool into a universal spec-fidelity layer for any development workflow.

| Phase | Capability | Impact |
|-------|-----------|--------|
| **Now** | Text-based pattern matching | Fast (< 500ms), zero config, no API keys needed |
| **Near-term** | GitHub Action / CI plugin | Block merges when fidelity drops below threshold |
| **Mid-term** | AST-based semantic analysis (tree-sitter) | Detect behavioral drift, not just keyword absence |
| **Long-term** | IDE plugin (VS Code / Kiro extension) | Real-time fidelity feedback as you code |
| **Long-term** | Multi-language support | Analyze any codebase against any spec format |

**Why this matters:** Every team using spec-driven development — especially with agentic coding tools — needs a fidelity gate between "tests pass" and "spec is satisfied." SpecDrift is that gate. The architecture (engine → API → integrations) is built to scale from solo developers to enterprise CI pipelines without changing the core drift detection logic.

---

## Demo Video

[VIDEO_URL] — *3 minute walkthrough (Day 11)*

---

## License

MIT

---

## Author

Solo submission — Ready, Spec, Ship Hackathon 2026
