"""Unit test untuk CLI SpecDrift."""

import json
from pathlib import Path

import pytest
from click.testing import CliRunner

from specdrift.cli import main


@pytest.fixture
def runner() -> CliRunner:
    """Runner Click untuk invoke CLI."""
    return CliRunner()


def test_cli_analyze_default_sample(runner: CliRunner) -> None:
    """CLI tanpa argumen memakai sample demo dan exit 1 (ada drift)."""
    hasil = runner.invoke(main, ["analyze"])

    assert hasil.exit_code == 1
    assert "Fidelity: 61%" in hasil.output
    assert "REQ-001" in hasil.output


def test_cli_analyze_json_format(runner: CliRunner, jalur_sample_spec: Path, jalur_sample_repo: Path) -> None:
    """Flag --format json menghasilkan JSON valid."""
    hasil = runner.invoke(
        main,
        [
            "analyze",
            "--spec",
            str(jalur_sample_spec),
            "--repo",
            str(jalur_sample_repo),
            "--format",
            "json",
        ],
    )

    assert hasil.exit_code == 1
    data = json.loads(hasil.output)
    assert data["fidelity_score"] == 61
    assert len(data["drifts"]) == 3


def test_cli_analyze_self(runner: CliRunner) -> None:
    """--self menganalisis engine terhadap MVP spec dengan fidelity >= 80%."""
    hasil = runner.invoke(main, ["analyze", "--self"])

    assert "Fidelity:" in hasil.output
    for baris in hasil.output.splitlines():
        if "Fidelity:" in baris:
            skor = int(baris.split("Fidelity:")[1].strip().replace("%", ""))
            assert skor >= 80
            break
    # Exit 0 jika tidak ada drift, 1 jika ada — fidelity >= 80% sudah divalidasi


def test_cli_spec_kosong_exit_2(runner: CliRunner, tmp_path: Path) -> None:
    """File spec kosong → exit code 2."""
    jalur_kosong = tmp_path / "kosong.md"
    jalur_kosong.write_text("", encoding="utf-8")
    jalur_repo = tmp_path / "repo"
    jalur_repo.mkdir()
    (jalur_repo / "app.py").write_text("x = 1", encoding="utf-8")

    hasil = runner.invoke(
        main,
        ["analyze", "--spec", str(jalur_kosong), "--repo", str(jalur_repo)],
    )

    assert hasil.exit_code == 2
    assert "kosong" in hasil.output.lower() or "Error" in hasil.output


def test_cli_version(runner: CliRunner) -> None:
    """--version menampilkan versi package."""
    hasil = runner.invoke(main, ["--version"])

    assert hasil.exit_code == 0
    assert "0.1.0" in hasil.output
