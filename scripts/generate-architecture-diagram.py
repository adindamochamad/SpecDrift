#!/usr/bin/env python3
"""Generate system architecture diagram for docs/assets/architecture.png."""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "docs" / "assets" / "architecture.png"

# Palet SpecDrift (gelap, mirip demo site)
BG = (12, 14, 20)
PANEL = (22, 26, 36)
BORDER = (55, 62, 82)
TEXT = (230, 234, 242)
MUTED = (140, 148, 168)
ACCENT = (99, 179, 237)
GREEN = (72, 187, 120)
ORANGE = (251, 146, 60)
PURPLE = (167, 139, 250)
CYAN = (56, 189, 248)


def _font(ukuran: int, tebal: bool = False) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    kandidat = [
        "/System/Library/Fonts/SFNS.ttf",
        "/System/Library/Fonts/Helvetica.ttc",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for jalur in kandidat:
        if Path(jalur).exists():
            try:
                indeks = 1 if tebal else 0
                return ImageFont.truetype(jalur, ukuran, index=indeks)
            except OSError:
                try:
                    return ImageFont.truetype(jalur, ukuran)
                except OSError:
                    continue
    return ImageFont.load_default()


def _kotak(
    draw: ImageDraw.ImageDraw,
    x: int,
    y: int,
    lebar: int,
    tinggi: int,
    judul: str,
    subjudul: str,
    warna_judul: tuple[int, int, int],
    isi: list[str] | None = None,
) -> None:
    """Gambar kotak komponen dengan judul dan isi opsional."""
    draw.rounded_rectangle(
        [(x, y), (x + lebar, y + tinggi)],
        radius=10,
        fill=PANEL,
        outline=BORDER,
        width=2,
    )
    draw.text((x + 14, y + 12), judul, fill=warna_judul, font=_font(15, tebal=True))
    draw.text((x + 14, y + 34), subjudul, fill=MUTED, font=_font(11))

    if isi:
        pos_y = y + 58
        for baris in isi:
            draw.text((x + 14, pos_y), baris, fill=TEXT, font=_font(11))
            pos_y += 18


def _panah(
    draw: ImageDraw.ImageDraw,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    label: str | None = None,
) -> None:
    """Gambar panah dengan label opsional."""
    draw.line([(x1, y1), (x2, y2)], fill=ACCENT, width=2)

    # Ujung panah sederhana
    if y2 > y1:
        draw.polygon([(x2, y2), (x2 - 6, y2 - 10), (x2 + 6, y2 - 10)], fill=ACCENT)
    elif x2 > x1:
        draw.polygon([(x2, y2), (x2 - 10, y2 - 6), (x2 - 10, y2 + 6)], fill=ACCENT)
    elif x2 < x1:
        draw.polygon([(x2, y2), (x2 + 10, y2 - 6), (x2 + 10, y2 + 6)], fill=ACCENT)

    if label:
        tengah_x = (x1 + x2) // 2
        tengah_y = (y1 + y2) // 2
        bbox = draw.textbbox((0, 0), label, font=_font(10))
        lebar_teks = bbox[2] - bbox[0]
        draw.rounded_rectangle(
            [(tengah_x - lebar_teks // 2 - 6, tengah_y - 10), (tengah_x + lebar_teks // 2 + 6, tengah_y + 10)],
            radius=4,
            fill=BG,
            outline=BORDER,
        )
        draw.text((tengah_x - lebar_teks // 2, tengah_y - 8), label, fill=CYAN, font=_font(10))


def buat_diagram() -> Image.Image:
    lebar, tinggi = 960, 640
    img = Image.new("RGB", (lebar, tinggi), BG)
    draw = ImageDraw.Draw(img)

    # Judul
    draw.text((32, 24), "SpecDrift — System Architecture", fill=TEXT, font=_font(22, tebal=True))
    draw.text((32, 54), "MVP stack · Ready → Spec → Ship Hackathon 2026", fill=MUTED, font=_font(12))

    # Layer atas: Web
    _kotak(draw, 300, 90, 360, 72, "Demo Website", "Next.js 15 · React Three Fiber · Vercel", PURPLE)

    # Layer tengah: API
    _kotak(draw, 300, 210, 360, 72, "FastAPI API", "Thin wrapper · CORS · OpenAPI /docs", ACCENT)

    # Layer bawah: Engine
    _kotak(
        draw,
        220,
        330,
        520,
        120,
        "SpecDrift Engine",
        "Python 3.11+ · CLI + core logic",
        GREEN,
        ["parser.py  →  scanner.py  →  differ.py  →  analyze.py"],
    )

    # Input / output
    _kotak(
        draw,
        40,
        500,
        200,
        100,
        "Spec Files",
        ".md · .kiro/specs/",
        ORANGE,
        ["requirements.md", "REQ-001 … REQ-004"],
    )
    _kotak(
        draw,
        280,
        500,
        200,
        100,
        "Codebase",
        "Repository scan",
        ORANGE,
        ["auth/", "api/", "tests/"],
    )
    _kotak(
        draw,
        520,
        500,
        200,
        100,
        "Drift Report",
        "JSON · table output",
        ORANGE,
        ["fidelity_score", "drifts[]"],
    )
    _kotak(
        draw,
        760,
        500,
        180,
        100,
        "Samples",
        "Demo fixtures",
        CYAN,
        ["naive-agent-repo", "golden-report.json"],
    )

    # Panah vertikal utama
    _panah(draw, 480, 162, 480, 210, "POST /analyze")
    _panah(draw, 480, 282, 480, 330)

    # Panah ke input/output
    _panah(draw, 140, 500, 360, 450)
    _panah(draw, 380, 500, 420, 450)
    _panah(draw, 620, 450, 620, 500)
    _panah(draw, 740, 500, 600, 420, "bundled")

    # Legend
    draw.rounded_rectangle([(32, 580), (928, 620)], radius=8, fill=PANEL, outline=BORDER)
    draw.text(
        (48, 592),
        "Judges: ./scripts/demo.sh  ·  CLI: specdrift analyze  ·  API docs: /docs  ·  Live: web-flax-xi-10.vercel.app",
        fill=MUTED,
        font=_font(10),
    )

    return img


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    img = buat_diagram()
    img.save(OUTPUT, "PNG", optimize=True)
    print(f"✓ {OUTPUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
