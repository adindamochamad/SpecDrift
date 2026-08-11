# Architecture � SpecDrift

> Desain teknis MVP � feasible solo 12 hari.

---

## 1. System Overview

![SpecDrift Architecture](./assets/architecture.png)

```
                    ???????????????????????????????????????
                    ?           Demo Website              ?
                    ?         (Next.js + R3F)             ?
                    ???????????????????????????????????????
                                   ? POST /analyze
                    ???????????????????????????????????????
                    ?           FastAPI API               ?
                    ?         (thin wrapper)              ?
                    ???????????????????????????????????????
                                   ?
                    ???????????????????????????????????????
                    ?        SpecDrift Engine             ?
                    ?  ????????????????????????????????  ?
                    ?  ? Parser  ? Scanner ?  Differ  ?  ?
                    ?  ????????????????????????????????  ?
                    ???????????????????????????????????????
                                   ?
              ???????????????????????????????????????????
              ?                    ?                    ?
    ????????????????????  ?????????????????  ?????????????????
    ?  Spec Files      ?  ?  Codebase     ?  ?  Drift Report ?
    ?  (.md / .kiro)   ?  ?  (directory)  ?  ?  (JSON/table) ?
    ????????????????????  ?????????????????  ?????????????????
```

---

## 2. Engine Modules (Python)

### `parser.py` � Spec Parser

**Input:** Markdown spec file path
**Output:** `list[Requirement]`

```python
@dataclass
class Requirement:
    id: str              # REQ-001
    teks: str            # Full requirement text
    kata_kunci: list[str] # Extracted MUST/SHALL keywords
    severity_default: str # critical jika contains MUST/PROHIBITED
```

**Parsing rules (MVP v1):**
- Detect headings `## REQ-XXX:` or numbered requirements
- Extract modal verbs: MUST, SHALL, REQUIRED, PROHIBITED, NOT acceptable
- Extract technical keywords: JWT, bcrypt, rate limit, etc.
- Fallback: split by `##` headings if no REQ- IDs

### `scanner.py` � Code Scanner

**Input:** Repository directory path
**Output:** `CodebaseSnapshot`

```python
@dataclass
class CodebaseSnapshot:
    berkas: list[BerkasCode]  # path + content
    indeks_kata: dict[str, list[str]]  # keyword ? file paths
    berkas_test: list[str]
```

**Scan rules (MVP v1):**
- Walk directory, skip `.git`, `node_modules`, `__pycache__`, `.venv`
- Read text files: `.py`, `.js`, `.ts`, `.php`, `.md`, `.json`
- Build keyword index for fast lookup
- Identify test files by path pattern (`test_`, `_test.`, `tests/`)

### `differ.py` � Drift Detector

**Input:** `list[Requirement]` + `CodebaseSnapshot`
**Output:** `DriftReport`

```python
@dataclass
class Drift:
    requirement_id: str
    severity: str          # critical | warning | info
    spec_mengatakan: str
    kode_menunjukkan: str
    confidence: float      # 0.0 - 1.0
    berkas_terkait: list[str]

@dataclass
class DriftReport:
    fidelity_score: int    # 0-100
    drifts: list[Drift]
    requirements_checked: int
    requirements_matched: int
    metode: str            # "pattern_v1"
```

**Matching algorithm (MVP v1 � pattern-based):**

```
For each requirement:
  1. Extract positive signals (MUST have X)
  2. Extract negative signals (MUST NOT have Y / NOT acceptable: Y)
  3. Search codebase index for X ? if not found: CRITICAL drift
  4. Search codebase index for Y ? if found: CRITICAL drift
  5. Check test files for theater patterns (assert True, mock everything)
  6. Calculate per-requirement match score
  7. Aggregate ? fidelity_score = weighted average
```

**Test theater detection heuristics:**
- `assert True` without real assertion
- `@patch` / `mock` covering entire function under test
- Test file exists but no import of module under test

### `cli.py` � CLI Entry

```bash
specdrift analyze --spec PATH --repo PATH [--format json|table]
specdrift analyze --self                    # dogfooding
specdrift version
```

---

## 3. API Layer (FastAPI)

### Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/health` | Health check |
| POST | `/analyze` | Run analysis on bundled sample |
| POST | `/analyze/custom` | Upload spec + repo (nice-to-have) |
| GET | `/samples/naive-agent` | Pre-computed report for demo |

### Request/Response

```python
# POST /analyze
{
  "sample": "naive-agent"  # predefined sample
}

# Response
{
  "fidelity_score": 61,
  "drifts": [...],
  "duration_ms": 245,
  "metode": "pattern_v1"
}
```

**Performance target:** < 500ms for sample repo

---

## 4. Web Layer (Next.js)

### Pages

| Route | Purpose |
|-------|---------|
| `/` | Full demo landing page |
| `/demo` | Standalone demo panel (embeddable) |

### Key Components

```
web/
??? app/
?   ??? page.tsx              # Landing + all sections
?   ??? layout.tsx            # Fonts, metadata
?   ??? globals.css           # Custom palette
??? components/
?   ??? hero/
?   ?   ??? HeroSection.tsx
?   ?   ??? SpecDriftScene.tsx  # R3F Three.js
?   ??? demo/
?   ?   ??? SideBySideDemo.tsx  # Centerpiece
?   ?   ??? SpecPanel.tsx
?   ?   ??? CodePanel.tsx
?   ?   ??? DriftReport.tsx
?   ??? sections/
?   ?   ??? HowItWorks.tsx
?   ?   ??? KiroWorkflow.tsx
?   ?   ??? ImpactComparison.tsx
?   ??? ui/
?       ??? Button.tsx
?       ??? CounterAnimation.tsx
??? lib/
    ??? api.ts                # Fetch /analyze
```

### State Flow Demo

```
User clicks "Run SpecDrift"
  ? setLoading(true)
  ? fetch POST /analyze { sample: "naive-agent" }
  ? animate fidelity counter 0 ? 61
  ? sequentially highlight drifts (stagger 400ms)
  ? setLoading(false)
```

---

## 5. Sample Fixtures

```
samples/
??? approved-spec/
?   ??? requirements.md       # 4 requirements
??? naive-agent-repo/
?   ??? auth/
?   ?   ??? session.py        # Violates REQ-001
?   ??? api/
?   ?   ??? routes.py         # Violates REQ-002
?   ??? tests/
?   ?   ??? test_auth.py      # Violates REQ-003 (theater)
?   ??? README.md
??? golden-report.json        # Expected output for tests
```

---

## 6. Deployment

| Service | Platform | URL Pattern |
|---------|----------|-------------|
| Web | Vercel | specdrift.vercel.app or custom |
| API | Railway / Fly.io | specdrift-api.up.railway.app |
| Source | GitHub Public | github.com/adindamochamad/SpecDrift |

### Environment Variables

```bash
# API
SPECDRIFT_SAMPLES_PATH=./samples
CORS_ORIGINS=https://specdrift.vercel.app

# Web
NEXT_PUBLIC_API_URL=https://specdrift-api.up.railway.app
```

---

## 7. Testing Strategy

### Engine Unit Tests

```python
# tests/test_parser.py
def test_parse_requirements_dari_markdown()
def test_extract_kata_kunci_must()

# tests/test_differ.py
def test_detect_jwt_vs_session_drift()
def test_detect_missing_rate_limit()
def test_detect_test_theater()
def test_fidelity_score_konsisten()

# tests/test_integration.py
def test_analyze_naive_agent_repo_matches_golden()
def test_self_analysis_above_threshold()
```

### API Tests

```python
def test_health_endpoint()
def test_analyze_returns_expected_shape()
def test_analyze_performance_under_500ms()
```

### E2E (Manual for Hackathon)

- [x] `./scripts/demo.sh` exits 0
- [x] Web demo button works on production URL
- [x] CLI works on fresh clone

---

## 8. MVP vs v2 Roadmap

| Feature | MVP (Hackathon) | v2 (Post-hackathon) |
|---------|-----------------|---------------------|
| Spec parsing | Markdown headings + MUST keywords | Structured YAML/JSON spec |
| Code analysis | Keyword index + pattern match | AST parsing (tree-sitter) |
| Languages | Python primary | JS/TS, PHP, Go |
| Test theater | Heuristic patterns | AST test analysis |
| CI integration | Story in README | GitHub Action |
| Upload via web | Pre-loaded samples only | Drag & drop zip |
| Scoring | Weighted keyword match | Semantic similarity (embeddings) |

---

## 9. Dependencies

### Engine (Python)

```
# pyproject.toml
dependencies = [
  "click>=8.1",
  "rich>=13.0",      # CLI table output
  "pydantic>=2.0",
]

[project.optional-dependencies]
dev = ["pytest>=8.0", "ruff>=0.4"]
```

### API

```
fastapi>=0.110
uvicorn[standard]>=0.27
```

### Web

```
next@15
react@19
@react-three/fiber
@react-three/drei
gsap
lenis
```

---

## 10. File Naming Convention

- Python variables/functions baru: **bahasa Indonesia** (snake_case)
- Python modules/classes existing pattern: English OK for OSS readability
- Comments: **bahasa Indonesia**
- API response keys: English (JSON convention)
- UI copy: English (juri international)
