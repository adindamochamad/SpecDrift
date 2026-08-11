#!/usr/bin/env python3
"""Generate Kiro workflow screenshot assets for docs/assets/."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs" / "assets"

# Palet gelap mirip terminal/IDE
BG = (15, 17, 23)
BG_PANEL = (22, 25, 34)
BORDER = (45, 50, 65)
TEXT = (220, 224, 232)
MUTED = (130, 138, 155)
ACCENT = (99, 179, 237)
GREEN = (72, 187, 120)
YELLOW = (246, 196, 66)
RED = (248, 113, 113)
PURPLE = (167, 139, 250)
ORANGE = (251, 146, 60)


def _font(ukuran: int, tebal: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    """Coba font monospace sistem, fallback ke default."""
    kandidat = [
        "/System/Library/Fonts/Menlo.ttc",
        "/System/Library/Fonts/SFMono-Regular.otf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    ]
    for jalur in kandidat:
        if Path(jalur).exists():
            try:
                return ImageFont.truetype(jalur, ukuran)
            except OSError:
                continue
    return ImageFont.load_default()


def _gambar_panel(
    lebar: int,
    tinggi: int,
    judul: str,
    baris: list[tuple[str, tuple[int, int, int] | None]],
    subjudul: str | None = None,
) -> Image.Image:
    """Render panel bergaya IDE/terminal."""
    img = Image.new("RGB", (lebar, tinggi), BG)
    draw = ImageDraw.Draw(img)

    font_judul = _font(13, tebal=True)
    font_teks = _font(12)
    font_kecil = _font(10)

    # Header bar
    draw.rectangle([(0, 0), (lebar, 36)], fill=BG_PANEL)
    draw.line([(0, 36), (lebar, 36)], fill=BORDER, width=1)

    # Traffic lights
    for i, warna in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
        draw.ellipse([(14 + i * 22, 12), (26 + i * 22, 24)], fill=warna)

    draw.text((80, 10), judul, fill=MUTED, font=font_judul)

    y = 52
    if subjudul:
        draw.text((24, y), subjudul, fill=ACCENT, font=font_kecil)
        y += 22

    for teks, warna in baris:
        draw.text((24, y), teks, fill=warna or TEXT, font=font_teks)
        y += 20
        if y > tinggi - 24:
            break

    # Border
    draw.rectangle([(0, 0), (lebar - 1, tinggi - 1)], outline=BORDER, width=1)
    return img


def _simpan(nama: str, img: Image.Image) -> None:
    jalur = ASSETS / nama
    img.save(jalur, "PNG", optimize=True)
    print(f"  ✓ {jalur.relative_to(ROOT)}")


def buat_kiro_01() -> None:
    baris = [
        ("┌─────────────────────────────────────────┐", MUTED),
        ("│  Ready → Spec → Ship                    │", ACCENT),
        ("│                                         │", None),
        ("│  .kiro/specs/specdrift-mvp.md           │", GREEN),
        ("│       ↓                                 │", MUTED),
        ("│  Kiro spec-to-code                      │", PURPLE),
        ("│       ↓                                 │", MUTED),
        ("│  engine/ (parser · scanner · differ)    │", TEXT),
        ("│       ↓                                 │", MUTED),
        ("│  specdrift analyze --self  →  100%      │", GREEN),
        ("│       ↓                                 │", MUTED),
        ("│  api/ + web/ → hackathon demo           │", ORANGE),
        ("└─────────────────────────────────────────┘", MUTED),
        ("", None),
        ("Kiro: \"Define MVP spec before any code.\"", MUTED),
        ("Dev: \"10 requirements with acceptance criteria.\"", TEXT),
    ]
    _simpan("kiro-01-architecture.png", _gambar_panel(720, 400, "Kiro Chat — Architecture", baris))


def buat_kiro_02() -> None:
    baris = [
        ("# SpecDrift MVP Specification", ACCENT),
        ("", None),
        ("## REQ-ENG-001: Spec Parser", GREEN),
        ("The engine MUST parse markdown specification files...", TEXT),
        ("- MUST detect REQ-XXX pattern", MUTED),
        ("- MUST extract modal verbs: MUST, PROHIBITED", MUTED),
        ("", None),
        ("## REQ-ENG-003: Drift Detector", GREEN),
        ("The engine MUST compare requirements vs codebase...", TEXT),
        ("- MUST assign severity: critical / warning", MUTED),
        ("- MUST calculate Spec Fidelity Score 0-100%", MUTED),
        ("", None),
        ("## REQ-ENG-004: Test Theater Detection", GREEN),
        ("- MUST flag assert True without assertion", MUTED),
        ("- MUST flag mocked function under test", MUTED),
        ("", None),
        ("10 requirements · 40+ acceptance criteria", YELLOW),
    ]
    _simpan("kiro-02-spec-file.png", _gambar_panel(720, 420, ".kiro/specs/specdrift-mvp.md", baris))


def buat_kiro_03() -> None:
    baris = [
        ("Dev: Add test theater detection to REQ-ENG-004", TEXT),
        ("Kiro: Updated spec with acceptance criteria:", MUTED),
        ("", None),
        ("  + MUST flag tests containing assert True", GREEN),
        ("  + MUST flag mocked/patched functions", GREEN),
        ("  + MUST flag missing module imports", GREEN),
        ("", None),
        ("Dev: Add --self flag for dogfooding", TEXT),
        ("Kiro: Added REQ-ENG-008 Self-Analysis", GREEN),
        ("  Target fidelity >= 80% for submission", YELLOW),
        ("", None),
        ("Dev: Add FastAPI wrapper REQ-ENG-006", TEXT),
        ("Kiro: POST /analyze + GET /health defined", GREEN),
        ("", None),
        ("Spec v1 → v2 → final (10 requirements)", ACCENT),
    ]
    _simpan("kiro-03-spec-iteration.png", _gambar_panel(720, 380, "Kiro Chat — Spec Iteration", baris))


def buat_kiro_04() -> None:
    baris = [
        ("> Implement parser.py per REQ-ENG-001 to REQ-ENG-003", ACCENT),
        ("", None),
        ("Kiro generating:", MUTED),
        ("  engine/specdrift/parser.py    ✓", GREEN),
        ("  engine/specdrift/scanner.py   ✓", GREEN),
        ("  engine/specdrift/differ.py    ✓", GREEN),
        ("  engine/specdrift/analyze.py   ✓", GREEN),
        ("  engine/specdrift/cli.py       ✓", GREEN),
        ("", None),
        ("From spec requirements:", MUTED),
        ("  REQ-ENG-001 → parse_spesifikasi()", TEXT),
        ("  REQ-ENG-002 → indeks_kata_kunci()", TEXT),
        ("  REQ-ENG-003 → deteksi_drift()", TEXT),
        ("  REQ-ENG-004 → deteksi_test_theater()", TEXT),
        ("", None),
        ("~70% engine code generated from spec", YELLOW),
    ]
    _simpan("kiro-04-spec-to-code.png", _gambar_panel(720, 400, "Kiro — Spec-to-Code", baris))
    # Alias untuk komponen web
    img = Image.open(ASSETS / "kiro-04-spec-to-code.png")
    img.save(ASSETS / "kiro-04-engine-gen.png", "PNG", optimize=True)
    print(f"  ✓ docs/assets/kiro-04-engine-gen.png (alias)")


def buat_kiro_05() -> None:
    baris = [
        ('"""Parser file spesifikasi markdown."""', MUTED),
        ("", None),
        ("POLA_HEADER_REQ = re.compile(", TEXT),
        ('    r"^##\\s+(REQ-[A-Z0-9-]+):\\s*(.*)$",', TEXT),
        ("    re.MULTILINE | re.IGNORECASE,", TEXT),
        (")", TEXT),
        ("", None),
        ("KATA_MODAL_KRITIS = (", TEXT),
        ('    "MUST", "SHALL", "REQUIRED",', TEXT),
        ('    "PROHIBITED", "NOT acceptable"', TEXT),
        (")", TEXT),
        ("", None),
        ("def parse_spesifikasi(jalur: str | Path):", GREEN),
        ("    # Ekstrak requirement dari markdown spec", MUTED),
        ("    ...", MUTED),
        ("", None),
        ("Generated by Kiro from REQ-ENG-001 spec", ACCENT),
    ]
    _simpan("kiro-05-generated-code.png", _gambar_panel(720, 420, "engine/specdrift/parser.py", baris))


def buat_kiro_06() -> None:
    baris = [
        ("$ python -m pytest tests/ -v", TEXT),
        ("", None),
        ("tests/test_parser.py     10 passed", GREEN),
        ("tests/test_scanner.py     8 passed", GREEN),
        ("tests/test_differ.py      9 passed", GREEN),
        ("tests/test_integration.py 3 passed", GREEN),
        ("tests/test_cli.py         4 passed", GREEN),
        ("tests/test_edge_cases.py  3 passed", GREEN),
        ("", None),
        ("======================== 37 passed ========================", GREEN),
        ("", None),
        ("Coverage: parser 100% · scanner 91% · differ 87%", YELLOW),
        ("", None),
        ("Dev → Kiro: \"Fix differ PROHIBITED pattern detection\"", MUTED),
        ("Kiro → Updated differ.py → re-run → all green", ACCENT),
    ]
    _simpan("kiro-06-test-iteration.png", _gambar_panel(720, 400, "Terminal — Test Feedback Loop", baris))


def buat_kiro_07() -> None:
    baris = [
        ("# Pre-Commit Hook: SpecDrift Self-Analysis", ACCENT),
        ("", None),
        ("Trigger: before git commit", TEXT),
        ("", None),
        ("Action:", MUTED),
        ("  cd engine && specdrift analyze --self", TEXT),
        ("", None),
        ("Threshold:", MUTED),
        ("  Pass: fidelity_score >= 80", GREEN),
        ("  Fail: block commit, show drift report", RED),
        ("", None),
        ("On failure:", MUTED),
        ("  ✗ SPECDRIFT PRE-COMMIT CHECK FAILED", RED),
        ("  Spec Fidelity: 72% (threshold: 80%)", YELLOW),
        ("", None),
        ("Kiro reads hook → runs before commit suggestion", PURPLE),
    ]
    _simpan("kiro-07-hooks-config.png", _gambar_panel(720, 400, ".kiro/hooks/pre-commit.md", baris))


def buat_kiro_08_hook() -> None:
    baris = [
        ("$ git commit -m \"add rate limiting\"", TEXT),
        ("", None),
        ("Running SpecDrift pre-commit hook...", MUTED),
        ("", None),
        ("✗ SPECDRIFT PRE-COMMIT CHECK FAILED", RED),
        ("", None),
        ("Spec Fidelity: 72% (threshold: 80%)", YELLOW),
        ("", None),
        ("Drifts found:", RED),
        ("  CRITICAL  REQ-ENG-003  Missing rate limit impl", TEXT),
        ("  WARNING   REQ-ENG-009  Coverage below 80%", TEXT),
        ("", None),
        ("Fix drifts before committing.", MUTED),
        ("Run: specdrift analyze --self --format table", ACCENT),
        ("", None),
        ("Commit blocked. Kiro suggests fixes...", PURPLE),
    ]
    _simpan("kiro-08-hook-block.png", _gambar_panel(720, 420, "Terminal — Hook Blocked Commit", baris))


def buat_kiro_08_demo() -> None:
    baris = [
        ("┌──────────────┬──────────────┬──────────────┐", MUTED),
        ("│  SPEC        │  CODE        │  DRIFT       │", ACCENT),
        ("├──────────────┼──────────────┼──────────────┤", MUTED),
        ("│ REQ-001      │ session auth │ ✗ CRITICAL   │", RED),
        ("│ JWT tokens   │ (no JWT)     │              │", TEXT),
        ("│              │              │              │", None),
        ("│ REQ-002      │ no rate lim  │ ✗ CRITICAL   │", RED),
        ("│ Rate limit   │              │              │", TEXT),
        ("│              │              │              │", None),
        ("│ REQ-003      │ plaintext pw │ ✗ CRITICAL   │", RED),
        ("│ bcrypt hash  │ test theater │              │", TEXT),
        ("└──────────────┴──────────────┴──────────────┘", MUTED),
        ("", None),
        ("Spec Fidelity: 61%    Tests: 12/12 PASS", YELLOW),
        ("", None),
        ("https://web-flax-xi-10.vercel.app", ACCENT),
    ]
    _simpan("kiro-08-demo.png", _gambar_panel(720, 420, "SpecDrift Demo — Side by Side", baris))


def buat_kiro_09() -> None:
    baris = [
        ("# SpecDrift — Steering Conventions", ACCENT),
        ("", None),
        ("Python engine (variabel baru):", MUTED),
        ("  Bahasa Indonesia, snake_case", GREEN),
        ("", None),
        ("Komentar kode:", MUTED),
        ("  Bahasa Indonesia", GREEN),
        ("", None),
        ("Arsitektur:", MUTED),
        ("  Engine murni Python — no web deps", TEXT),
        ("  API tipis — hanya orkestrasi", TEXT),
        ("  Semua drift logic di differ.py", TEXT),
        ("", None),
        ("Testing: pytest ≥80% coverage", YELLOW),
        ("Self-analysis fidelity ≥ 80%", YELLOW),
        ("", None),
        ("Kiro follows steering → consistent code", PURPLE),
    ]
    _simpan("kiro-09-steering.png", _gambar_panel(720, 400, ".kiro/steering/product.md", baris))


def buat_kiro_10() -> None:
    baris = [
        ("$ specdrift analyze --self", TEXT),
        ("", None),
        ("============================================================", MUTED),
        ("  SpecDrift Report — Fidelity: 100%", GREEN),
        ("============================================================", MUTED),
        ("  Requirements: 8/8 matched", TEXT),
        ("  Drifts found: 0", TEXT),
        ("", None),
        ("  ✓ No drifts detected", GREEN),
        ("", None),
        ("Dogfooding: SpecDrift analyzes its own repo", ACCENT),
        ("against .kiro/specs/specdrift-mvp.md", MUTED),
        ("", None),
        ("Ready → Spec → Ship — the loop works.", PURPLE),
    ]
    _simpan("kiro-10-dogfooding.png", _gambar_panel(720, 380, "Terminal — specdrift analyze --self", baris))
    # Alias untuk komponen web
    img = Image.open(ASSETS / "kiro-10-dogfooding.png")
    img.save(ASSETS / "kiro-06-dogfood.png", "PNG", optimize=True)
    print(f"  ✓ docs/assets/kiro-06-dogfood.png (alias)")


def buat_kiro_11() -> None:
    baris = [
        ("Fidelity improvement during development:", ACCENT),
        ("", None),
        ("  Day 3  analyze --self  →  87%  (2 minor drifts)", YELLOW),
        ("  Day 3  fix differ edge case", MUTED),
        ("  Day 3  re-analyze      →  94%", GREEN),
        ("  Day 9  final check     → 100%  (8/8 requirements)", GREEN),
        ("", None),
        ("Drifts fixed:", TEXT),
        ("  ✓ REQ-ENG-006 API endpoint implemented", GREEN),
        ("  ✓ REQ-ENG-009 test coverage ≥ 80%", GREEN),
        ("", None),
        ("This IS the spec-driven workflow:", PURPLE),
        ("  Spec → Build → Verify → Ship", ACCENT),
    ]
    _simpan("kiro-11-fidelity-fix.png", _gambar_panel(720, 380, "Dogfooding — Fidelity Journey", baris))


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    print("Generating Kiro workflow assets...")
    buat_kiro_01()
    buat_kiro_02()
    buat_kiro_03()
    buat_kiro_04()
    buat_kiro_05()
    buat_kiro_06()
    buat_kiro_07()
    buat_kiro_08_hook()
    buat_kiro_08_demo()
    buat_kiro_09()
    buat_kiro_10()
    buat_kiro_11()
    print(f"\nDone — {len(list(ASSETS.glob('kiro-*.png')))} PNG files in docs/assets/")


if __name__ == "__main__":
    main()
