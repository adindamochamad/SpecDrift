# SpecDrift

**The spec fidelity guard for agentic development.**

> What happens when your agent ships code that passes every test � but doesn't match the spec you approved?

Built for the [Ready, Spec, Ship Hackathon](https://codingagents.fyi/hackathon/kiro/) sponsored by Kiro.

---

## The Problem

Agentic coding tools can produce code that:

- Passes all unit tests ?
- Builds successfully ?
- **Does not implement what the approved spec says** ?

Traditional CI only checks *"does it break?"* � not *"does it match what we agreed to build?"*

SpecDrift closes that gap.

---

## What SpecDrift Does

1. **Parses** your approved specification (`.kiro/specs/`, markdown requirements)
2. **Scans** the actual codebase for implementation evidence
3. **Reports** divergences with a **Spec Fidelity Score** (0�100%)

```
Tests: 12/12 PASS  |  Spec Fidelity: 61%  |  3 CRITICAL drifts
```

---

## Live Demo

| | URL |
|---|---|
| **Website** | `[LIVE_URL]` � *coming soon* |
| **API** | `[API_URL]` � *coming soon* |

### Quick Try (Local)

```bash
git clone https://github.com/adindamochamad/SpecDrift
cd SpecDrift

# Install engine + API (venv recommended)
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
# curl -X POST http://localhost:8000/analyze -H "Content-Type: application/json" -d '{"sample":"naive-agent"}'

# Expected output:
# Spec Fidelity: 61%
# Drifts found: 3 critical
```

---

## How Kiro Was Used

This project was built using **Kiro** spec-driven development:

| Phase | Kiro Feature | What We Did |
|-------|-------------|-------------|
| Spec | `.kiro/specs/` | Wrote MVP spec before any code |
| Build | Spec-to-code | Kiro implemented engine from spec |
| Test | Agent hooks | Pre-commit hook runs SpecDrift on self |
| Ship | Steering files | Coding conventions enforced |

See [docs/05-KIRO-WORKFLOW.md](./docs/05-KIRO-WORKFLOW.md) for the full workflow with screenshots and conversation examples.

**Dogfooding:** SpecDrift analyzes its own repository. Run `specdrift analyze --self` to see our spec fidelity score.

---

## Architecture

```
???????????????     ????????????????     ???????????????????
?  Spec File  ??????? SpecDrift    ???????  Drift Report   ?
?  (.md/.kiro)?     ? Engine       ?     ?  + Fidelity %   ?
???????????????     ????????????????     ???????????????????
                           ?
                    ????????????????
                    ?  Codebase    ?
                    ?  (scan)      ?
                    ????????????????
```

- **Engine:** Python � requirement extraction, pattern matching, scoring
- **API:** FastAPI � `/analyze` endpoint for web demo
- **Web:** Next.js � interactive side-by-side demo for judges

Full details: [docs/04-ARCHITECTURE.md](./docs/04-ARCHITECTURE.md)

---

## Project Structure

```
SpecDrift/
??? engine/          # Python CLI + core logic
??? api/             # FastAPI REST wrapper
??? web/             # Next.js demo website
??? samples/         # Demo fixtures (naive agent repo + spec)
??? .kiro/           # Kiro specs & steering (required by hackathon)
??? docs/            # Strategy & documentation
```

---

## Testing Instructions (For Judges)

### Prerequisites

- Python 3.11+
- Node.js 20+ (for web demo only)

### Test 1: CLI Analysis

```bash
cd engine
pip install -e ".[dev]"
pytest tests/ -v

specdrift analyze \
  --spec ../samples/approved-spec/requirements.md \
  --repo ../samples/naive-agent-repo \
  --format json
```

**Expected:** JSON report with `fidelity_score` < 70 and `drifts` array with ? 3 items.

### Test 2: Self-Analysis (Dogfooding)

```bash
specdrift analyze --self
```

**Expected:** Fidelity score ? 85% (we practice what we preach).

### Test 3: Web Demo

```bash
cd web && npm install && npm run dev
# Open http://localhost:3000
# Click "Run SpecDrift" on the demo panel
```

**Expected:** Side-by-side view showing spec vs code vs drift report within 3 seconds.

### Test 4: API

```bash
cd api && pip install -r requirements.txt
uvicorn app.main:app --reload

curl -X POST http://localhost:8000/analyze \
  -H "Content-Type: application/json" \
  -d '{"spec_path": "requirements.md", "repo_path": "./samples/naive-agent-repo"}'
```

---

## Demo Video

[VIDEO_URL] � *3 minute walkthrough*

---

## License

MIT

---

## Author

Solo submission � Ready, Spec, Ship Hackathon 2026
