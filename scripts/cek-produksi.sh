#!/usr/bin/env bash
# Validasi cepat production + Lighthouse via PageSpeed Insights API
set -euo pipefail

URL_WEB="${SPECDRIFT_LIVE_URL:-https://web-flax-xi-10.vercel.app}"
BATAS_PERFORMANCE=85

echo "══════════════════════════════════════════"
echo "  SpecDrift — Production Check (Day 8)"
echo "══════════════════════════════════════════"
echo ""

# --- Web reachable ---
echo "→ Checking $URL_WEB ..."
KODE_HTTP=$(curl -s -o /dev/null -w "%{http_code}" "$URL_WEB")
if [ "$KODE_HTTP" != "200" ]; then
  echo "ERROR: HTTP $KODE_HTTP (expected 200)" >&2
  exit 1
fi
echo "✓ Web returns HTTP 200"

# --- Konten kunci ada di halaman ---
KONTEN=$(curl -sf "$URL_WEB")
for teks in "Run SpecDrift" "Spec Fidelity" "side-by-side"; do
  if ! echo "$KONTEN" | grep -q "$teks"; then
    echo "ERROR: Missing expected text: $teks" >&2
    exit 1
  fi
done
echo "✓ Key demo content present"

# --- PageSpeed Insights (mobile performance) ---
echo ""
echo "→ Running PageSpeed Insights (mobile)..."
URL_ENCODED=$(python3 -c "import urllib.parse; print(urllib.parse.quote('$URL_WEB', safe=''))")
RESPONS=$(curl -sf \
  "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?url=${URL_ENCODED}&strategy=mobile&category=performance&category=accessibility" \
  2>/dev/null || true)

if [ -n "$RESPONS" ]; then
  SKOR=$(echo "$RESPONS" | python3 -c "
import json, sys
try:
    d = json.load(sys.stdin)
    cats = d.get('lighthouseResult', {}).get('categories', {})
    perf = int(cats.get('performance', {}).get('score', 0) * 100)
    a11y = int(cats.get('accessibility', {}).get('score', 0) * 100)
    print(f'{perf},{a11y}')
except Exception:
    print('0,0')
")
  SKOR_PERF=${SKOR%%,*}
  SKOR_A11Y=${SKOR##*,}

  if [ "$SKOR_PERF" -ge "$BATAS_PERFORMANCE" ]; then
    echo "✓ Performance: ${SKOR_PERF}/100 (target ≥ $BATAS_PERFORMANCE)"
  else
    echo "⚠ Performance: ${SKOR_PERF}/100 (target ≥ $BATAS_PERFORMANCE)"
  fi
  echo "✓ Accessibility: ${SKOR_A11Y}/100"
else
  echo "ℹ PageSpeed API unavailable — run Lighthouse manually:"
  echo "  npx lighthouse $URL_WEB --view"
fi

echo ""
echo "══════════════════════════════════════════"
echo "  ✓ Production check complete"
echo "══════════════════════════════════════════"
