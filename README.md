<div align="center">

# SpecDrift

### The spec fidelity guard for agentic development.

[![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB?style=flat-square&logo=python&logoColor=white)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com)
[![Next.js 15](https://img.shields.io/badge/Next.js_15-000?style=flat-square&logo=next.js&logoColor=white)](https://nextjs.org)
[![License: MIT](https://img.shields.io/badge/license-MIT-yellow?style=flat-square)](./LICENSE)
[![Spec Fidelity](https://img.shields.io/badge/spec_fidelity-100%25-00dc82?style=flat-square)](#dogfooding)
[![Tests](https://img.shields.io/badge/tests-45_passing-00dc82?style=flat-square)](#testing-instructions-for-judges)

<br />

> What happens when your agent ships code that passes every test — but doesn't match the spec you approved?

**[Live Demo](https://web-flax-xi-10.vercel.app)** · **[Try Locally](#quick-try)** · **[Watch Video](#demo-video)**

<br />

<img src="./docs/assets/kiro-08-demo.png" alt="SpecDrift Demo — side-by-side spec vs code vs drift report" width="680" />

</div>

---

Built for the [Ready, Spec, Ship Hackathon](https://codingagents.fyi/hackathon/kiro/) sponsored by Kiro.

## The Problem

Agentic coding tools can produce code that:

- Passes all unit tests ✓
- Builds successfully ✓
- **Does not implement what the approved spec says** ✗

Traditional CI only checks *"does it break?"* — not *"does it match what we agreed to build?"*

SpecDrift closes that gap.

---

## What SpecDrift Does

```
┌─────────────────────────────────────────────────────────────┐
│  Tests: 12/12 PASS  │  Spec Fidelity: 61%  │  3 CRITICAL  │
└─────────────────────────────────────────────────────────────┘
```

1. **Parses** your approved specification (`.kiro/specs/`, markdown requirements)
2. **Scans** the actual codebase for implementation evidence
3. **Reports** divergences with a **Spec Fidelity Score** (0–100%)

---

## Live Demo

| | URL |
|---|---|
| 🌐 **Website** | **https://web-flax-xi-10.vercel.app** |
| 📦 **GitHub** | https://github.com/adindamochamad/SpecDrift |
| 🔌 **API (local)** | `http://localhost:8000` — see [API docs](#api-documentation) |

> The production website includes a built-in fallback to the golden report — judges can try the demo without any local setup.

---

## Quick Try

```bash
git clone https://github.com/adindamochamad/SpecDrift
cd SpecDrift

# ⚡ One-command demo (recommended for judges)
./scripts/demo.sh
```

Or step-by-step:

```bash
cd engine
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

# Run analysis on sample repo
specdrift analyze \
  --spec ../samples/approved-spec/requirements.md \
  --repo ../samples/naive-agent-repo
```

<details>
<summary><strong>Expected output</strong></summary>

```
============================================================
  SpecDrift Report — Fidelity: 61%
============================================================
  Requirements: 4 checked
  Drifts found: 3 critical

  ✗ REQ-001 [CRITICAL] Authentication
    Spec:  JWT token-based auth
    Code:  Session-based auth detected
    Files: auth/session.py

  ✗ REQ-002 [CRITICAL] Rate Limiting
    Spec:  API rate limiting required
    Code:  No rate limiting implementation found
    Files: api/routes.py

  ✗ REQ-003 [CRITICAL] Password Storage
    Spec:  Secure hashing required
    Code:  Test theater detected — tests pass without real verification
    Files: tests/test_auth.py
```

Exit code: `1` (drifts detected)

</details>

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
$ specdrift analyze --self

============================================================
  SpecDrift Report — Fidelity: 100%
============================================================
  Requirements: 8/8 matched
  Drifts found: 0

  ✓ No drifts detected
```

During development, fidelity improved from 87% → 94% → **100%** as drifts were found and fixed — proving the spec-driven loop works.

### Screenshots & Full Workflow

See [docs/05-KIRO-WORKFLOW.md](./docs/05-KIRO-WORKFLOW.md) for the complete workflow with 14 screenshots.

<details>
<summary><strong>Preview: Dogfooding screenshot</strong></summary>

![Dogfooding — 100% fidelity](./docs/assets/kiro-10-dogfooding.png)

</details>

---

## Architecture

<img src="./docs/assets/architecture.png" alt="SpecDrift System Architecture" width="680" />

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

<details>
<summary><strong>Example request & response</strong></summary>

```bash
curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"sample": "naive-agent"}'
```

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

</details>

---

## Project Structure

```
SpecDrift/
├── engine/              # Python CLI + core logic (parser → scanner → differ)
│   ├── specdrift/       # Main package
│   └── tests/           # 37 pytest tests, 92% coverage
├── api/                 # FastAPI REST wrapper (8 tests)
│   └── app/
├── web/                 # Next.js 15 demo website (Three.js hero, live demo panel)
│   └── components/
├── samples/             # Demo fixtures
│   ├── approved-spec/   # requirements.md (4 requirements)
│   ├── naive-agent-repo/# Deliberately drifted implementation
│   └── golden-report.json
├── .kiro/               # Kiro specs, steering & hooks
├── docs/                # Architecture, workflow, strategy
└── scripts/
    ├── demo.sh          # One-command judge demo
    └── cek-produksi.sh  # Production smoke test
```

---

## Testing Instructions (For Judges)

### Prerequisites

- Python 3.11+
- Node.js 20+ (for web demo only — optional)

### One-Command Demo (Recommended)

```bash
./scripts/demo.sh
```

> Runs engine + API tests, CLI analysis, self-analysis, and checks production web.
> Takes ~30 seconds on a fresh clone.

### Manual Tests

<details>
<summary><strong>Test 1: CLI Analysis</strong></summary>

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

</details>

<details>
<summary><strong>Test 2: Self-Analysis (Dogfooding)</strong></summary>

```bash
specdrift analyze --self
```

**Expected:** Fidelity score 100%, exit code `0`, 8/8 requirements matched.

</details>

<details>
<summary><strong>Test 3: Web Demo</strong></summary>

```bash
cd web && npm install && npm run dev
# Open http://localhost:3000
# Click "Run SpecDrift" on the demo panel
```

**Expected:** Side-by-side view showing spec vs code vs drift report within 3 seconds. Production URL works without local setup: https://web-flax-xi-10.vercel.app

</details>

<details>
<summary><strong>Test 4: API</strong></summary>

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

**Expected:** Health returns `{"status":"ok"}`, analyze returns fidelity 61% in < 500ms.

</details>

---

## Troubleshooting

<details>
<summary><strong>Common issues & solutions</strong></summary>

| Problem | Solution |
|---------|----------|
| `python3: command not found` | Install Python 3.11+ (`brew install python@3.12`) |
| `specdrift: command not found` | Activate venv: `source engine/.venv/bin/activate` then `pip install -e engine/.[dev]` |
| `pytest` fails on import | Run from `engine/` with venv active, or use `./scripts/demo.sh` which sets up venv automatically |
| Web demo shows loading forever | API not required — production site falls back to golden report. For local API, set `NEXT_PUBLIC_API_URL=http://localhost:8000` |
| `curl` to API fails | Start server: `cd api && uvicorn app.main:app --reload --port 8000` |
| Self-analysis < 85% | Run from repo root; ensure `.kiro/specs/specdrift-mvp.md` exists |

</details>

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

[VIDEO_URL] — *3 minute walkthrough*

---

## License

MIT

---

<div align="center">

**Solo submission** · Ready, Spec, Ship Hackathon 2026

Built with [Kiro](https://kiro.dev) · Powered by spec-driven development

</div>
