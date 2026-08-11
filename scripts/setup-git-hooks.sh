#!/usr/bin/env bash
# Aktifkan git hooks proyek (hapus attribution Cursor dari commit)
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

chmod +x .githooks/prepare-commit-msg
git config core.hooksPath .githooks

echo "✓ Git hooks aktif: core.hooksPath = .githooks"
echo "  Hook prepare-commit-msg akan hapus Co-authored-by: Cursor otomatis."
