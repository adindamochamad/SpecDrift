"""CLI entry point SpecDrift."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import click

from specdrift import __version__
from specdrift.analyze import analisis_repo
from specdrift.exceptions import SpecDriftError

ROOT_PROYEK = Path(__file__).resolve().parents[2]
SAMPLE_SPEC = ROOT_PROYEK / "samples" / "approved-spec" / "requirements.md"
SAMPLE_REPO = ROOT_PROYEK / "samples" / "naive-agent-repo"
MVP_SPEC = ROOT_PROYEK / ".kiro" / "specs" / "specdrift-mvp.md"


@click.group()
@click.version_option(version=__version__, prog_name="specdrift")
def main() -> None:
    """SpecDrift — deteksi drift antara spesifikasi dan implementasi kode."""


@main.command("analyze")
@click.option("--spec", "jalur_spec", type=click.Path(exists=True, path_type=Path), help="Path file spesifikasi")
@click.option("--repo", "jalur_repo", type=click.Path(exists=True, path_type=Path), help="Path direktori repositori")
@click.option("--self", "analisis_diri", is_flag=True, help="Analisis engine terhadap MVP spec")
@click.option("--format", "format_keluaran", type=click.Choice(["json", "table"]), default="table")
def perintah_analyze(
    jalur_spec: Path | None,
    jalur_repo: Path | None,
    analisis_diri: bool,
    format_keluaran: str,
) -> None:
    """Analisis fidelitas spesifikasi terhadap codebase."""
    try:
        if analisis_diri:
            jalur_spec = MVP_SPEC
            jalur_repo = ROOT_PROYEK / "engine"
        elif jalur_spec is None or jalur_repo is None:
            # Default ke sample demo jika tidak ada argumen
            jalur_spec = jalur_spec or SAMPLE_SPEC
            jalur_repo = jalur_repo or SAMPLE_REPO

        mode = "self" if analisis_diri else "default"
        laporan = analisis_repo(jalur_spec, jalur_repo, mode_analisis=mode)
        _tampilkan_laporan(laporan, format_keluaran)

        # Exit code: 0 sukses tanpa drift, 1 ada drift
        sys.exit(0 if not laporan.drifts else 1)

    except SpecDriftError as err:
        click.echo(f"Error: {err}", err=True)
        sys.exit(2)
    except (FileNotFoundError, NotADirectoryError) as err:
        click.echo(f"Error: {err}", err=True)
        sys.exit(2)


def _tampilkan_laporan(laporan, format_keluaran: str) -> None:
    """Render laporan ke stdout."""
    if format_keluaran == "json":
        data = {
            "fidelity_score": laporan.fidelity_score,
            "requirements_checked": laporan.requirements_checked,
            "requirements_matched": laporan.requirements_matched,
            "metode": laporan.metode,
            "drifts": [
                {
                    "requirement_id": d.requirement_id,
                    "severity": d.severity,
                    "spec_mengatakan": d.spec_mengatakan,
                    "kode_menunjukkan": d.kode_menunjukkan,
                    "confidence": d.confidence,
                    "berkas_terkait": d.berkas_terkait,
                }
                for d in laporan.drifts
            ],
        }
        click.echo(json.dumps(data, indent=2, ensure_ascii=False))
        return

    # Format tabel teks sederhana
    click.echo("")
    click.echo("=" * 60)
    click.echo(f"  SpecDrift Report — Fidelity: {laporan.fidelity_score}%")
    click.echo("=" * 60)
    click.echo(
        f"  Requirements: {laporan.requirements_matched}/{laporan.requirements_checked} matched"
    )
    click.echo(f"  Drifts found: {len(laporan.drifts)}")
    click.echo("")

    if not laporan.drifts:
        click.echo("  ✓ No drifts detected")
        click.echo("")
        return

    for drift in laporan.drifts:
        label = drift.severity.upper()
        warna_label = {
            "CRITICAL": "red",
            "WARNING": "yellow",
            "INFO": "blue",
        }.get(label, "white")
        click.echo(
            f"  [{click.style(label, fg=warna_label, bold=True)}] {drift.requirement_id}"
        )
        click.echo(f"    Spec:  {drift.spec_mengatakan}")
        click.echo(f"    Code:  {drift.kode_menunjukkan}")
        if drift.berkas_terkait:
            click.echo(f"    Files: {', '.join(drift.berkas_terkait)}")
        click.echo(f"    Confidence: {drift.confidence:.0%}")
        click.echo("")

    click.echo("=" * 60)
    click.echo("")


if __name__ == "__main__":
    main()
