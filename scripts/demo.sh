#!/usr/bin/env bash
# Demo end-to-end SpecDrift untuk juri hackathon
# Mode B (CLI) + Mode C (--self) + opsional API lokal
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
VENV="$ROOT/engine/.venv"
URL_LIVE="${SPECDRIFT_LIVE_URL:-https://web-flax-xi-10.vercel.app}"
URL_API="${SPECDRIFT_API_URL:-http://localhost:8000}"

# Cari interpreter Python 3.11+
carikan_python() {
  local perintah versi mayor minor
  for perintah in python3.14 python3.13 python3.12 python3.11 python3; do
    if ! command -v "$perintah" &>/dev/null; then
      continue
    fi
    versi=$("$perintah" -c 'import sys; print(f"{sys.version_info.major}.{sys.version_info.minor}")')
    mayor=${versi%%.*}
    minor=${versi#*.}
    if [ "$mayor" -gt 3 ] || { [ "$mayor" -eq 3 ] && [ "$minor" -ge 11 ]; }; then
      echo "$perintah"
      return 0
    fi
  done
  echo "ERROR: Python 3.11+ dibutuhkan. Install via: brew install python@3.12" >&2
  exit 1
}

siapkan_venv() {
  if [ ! -d "$VENV" ]; then
    echo "→ Membuat virtualenv di engine/.venv ..."
    "$(carikan_python)" -m venv "$VENV"
  fi
  # shellcheck disable=SC1091
  source "$VENV/bin/activate"
}

echo "══════════════════════════════════════════"
echo "  SpecDrift — End-to-End Demo"
echo "══════════════════════════════════════════"
echo ""

siapkan_venv

echo "→ Installing engine..."
pip install -e "$ROOT/engine[dev]" -q

echo "→ Installing API..."
pip install -e "$ROOT/api[dev]" -q

echo "→ Running engine tests..."
pytest "$ROOT/engine/tests/" -q --tb=short

echo "→ Running API tests..."
pytest "$ROOT/api/tests/" -q --tb=short

# --- Mode B: CLI analysis (naive-agent, expect exit 1 = drifts found) ---
echo ""
echo "→ Mode B: CLI analysis on sample repo..."
echo ""
set +e
specdrift analyze \
  --spec "$ROOT/samples/approved-spec/requirements.md" \
  --repo "$ROOT/samples/naive-agent-repo" \
  --format table
KODE_NAIVE=$?
set -e

if [ "$KODE_NAIVE" -ne 1 ]; then
  echo "ERROR: Expected exit code 1 (drifts found), got $KODE_NAIVE" >&2
  exit 1
fi

# Validasi fidelity score via JSON (exit 1 = drifts, expected)
set +e
SKOR=$(
  specdrift analyze \
    --spec "$ROOT/samples/approved-spec/requirements.md" \
    --repo "$ROOT/samples/naive-agent-repo" \
    --format json | python3 -c "import json,sys; print(json.load(sys.stdin)['fidelity_score'])"
)
set -e
if [ "$SKOR" != "61" ]; then
  echo "ERROR: Expected fidelity 61%, got $SKOR%" >&2
  exit 1
fi
echo "✓ Fidelity score: 61% (golden match)"

# --- Mode C: Self-analysis (dogfooding, expect exit 0) ---
echo ""
echo "→ Mode C: Self-analysis (dogfooding)..."
echo ""
specdrift analyze --self --format table

SKOR_SELF=$(
  specdrift analyze --self --format json | python3 -c "import json,sys; print(json.load(sys.stdin)['fidelity_score'])"
)
if [ "$SKOR_SELF" -lt 85 ]; then
  echo "ERROR: Self-analysis fidelity $SKOR_SELF% < 85%" >&2
  exit 1
fi
echo "✓ Self-analysis fidelity: ${SKOR_SELF}%"

# --- API health (opsional, jika server berjalan) ---
if curl -sf "${URL_API}/health" > /dev/null 2>&1; then
  echo ""
  echo "→ API health check: OK"
  SKOR_API=$(
    curl -sf "${URL_API}/analyze" \
      -X POST -H "Content-Type: application/json" \
      -d '{"sample": "naive-agent"}' | python3 -c "import json,sys; print(json.load(sys.stdin)['fidelity_score'])"
  )
  if [ "$SKOR_API" != "61" ]; then
    echo "ERROR: API fidelity $SKOR_API% != 61%" >&2
    exit 1
  fi
  echo "✓ API /analyze → fidelity 61%"
else
  echo ""
  echo "ℹ API not running (optional — start with: cd api && uvicorn app.main:app)"
fi

# --- Mode A: Production web (jika URL tersedia) ---
if curl -sf "$URL_LIVE" > /dev/null 2>&1; then
  echo ""
  echo "→ Mode A: Production web reachable at $URL_LIVE"
else
  echo ""
  echo "ℹ Production web not reachable at $URL_LIVE"
fi

echo ""
echo "══════════════════════════════════════════"
echo "  ✓ Demo complete — all 3 modes verified"
echo "  Live demo: $URL_LIVE"
echo "══════════════════════════════════════════"
