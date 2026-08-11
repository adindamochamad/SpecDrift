"use client";

import { useCallback, useState } from "react";

import { PenghitungFidelitas } from "@/components/PenghitungFidelitas";
import { KodeTerhighlight } from "@/components/KodeTerhighlight";
import { jalankanAnalisis } from "@/lib/api";
import { ESTIMASI_TES, KONTEN_KODE, KONTEN_SPEC } from "@/lib/data-demo";
import type { DriftItem, LaporanAnalisis, StatusAnalisis } from "@/lib/types";

const DRIFT_STATIS: DriftItem[] = [
  {
    requirement_id: "REQ-001",
    severity: "critical",
    spec_mengatakan: "JWT with refresh tokens",
    kode_menunjukkan: "session-based auth in auth/session.py",
    confidence: 0.92,
    berkas_terkait: ["auth/session.py"],
  },
  {
    requirement_id: "REQ-002",
    severity: "critical",
    spec_mengatakan: "Rate limit 100/min, return 429",
    kode_menunjukkan: "No rate limiting implementation found",
    confidence: 0.88,
    berkas_terkait: ["api/routes.py"],
  },
  {
    requirement_id: "REQ-003",
    severity: "critical",
    spec_mengatakan: "bcrypt cost ≥ 12",
    kode_menunjukkan: "Test uses assert True without bcrypt verification",
    confidence: 0.85,
    berkas_terkait: ["tests/test_auth.py"],
  },
];

function labelSeverity(severity: string): string {
  return severity.toUpperCase();
}

function kelasSeverity(severity: string): string {
  if (severity === "critical") return "drift-critical";
  if (severity === "warning") return "drift-warning";
  return "drift-info";
}

interface PanelKodeProps {
  judul: string;
  subjudul?: string;
  konten: string;
  bahasa: "markdown" | "python";
  sedangScan?: boolean;
  badge?: string;
  kelasBadge?: string;
}

function PanelKode({
  judul,
  subjudul,
  konten,
  bahasa,
  sedangScan = false,
  badge,
  kelasBadge = "",
}: PanelKodeProps) {
  return (
    <div className="panel-kode">
      <header className="panel-header panel-header--chrome">
        <div className="panel-chrome-dots" aria-hidden="true">
          <span className="chrome-dot chrome-dot--merah" />
          <span className="chrome-dot chrome-dot--kuning" />
          <span className="chrome-dot chrome-dot--hijau" />
        </div>
        <div className="panel-header-konten">
          <h3 className="panel-title">{judul}</h3>
          {subjudul && <p className="panel-subtitle">{subjudul}</p>}
        </div>
        {badge && (
          <span className={`panel-badge ${kelasBadge}`}>{badge}</span>
        )}
      </header>
      <div className="panel-body relative overflow-hidden">
        {sedangScan && (
          <>
            <div className="scan-overlay" aria-hidden="true" />
            <div className="scan-line" aria-hidden="true" />
            <div className="scan-line scan-line--delay" aria-hidden="true" />
          </>
        )}
        <KodeTerhighlight konten={konten} bahasa={bahasa} />
      </div>
    </div>
  );
}

export function DemoBersebelahan() {
  const [status, setStatus] = useState<StatusAnalisis>("idle");
  const [laporan, setLaporan] = useState<LaporanAnalisis | null>(null);
  const [pesanError, setPesanError] = useState<string | null>(null);
  const [driftTerhighlight, setDriftTerhighlight] = useState<string[]>([]);

  const daftarDrift = laporan?.drifts ?? DRIFT_STATIS;
  const skorFidelitas = laporan?.fidelity_score ?? 61;
  const sedangAnimasi = status === "selesai";

  const jalankan = useCallback(async () => {
    setStatus("memuat");
    setPesanError(null);
    setLaporan(null);
    setDriftTerhighlight([]);

    try {
      const hasil = await jalankanAnalisis("naive-agent");

      // Tunggu scan line selesai (~800ms) sebelum tampilkan hasil
      await new Promise((resolve) => setTimeout(resolve, 800));

      setLaporan(hasil);
      setStatus("selesai");

      // Highlight drift secara berurutan
      hasil.drifts.forEach((drift, indeks) => {
        setTimeout(() => {
          setDriftTerhighlight((sebelumnya) => [
            ...sebelumnya,
            drift.requirement_id,
          ]);
        }, 1200 + indeks * 400);
      });
    } catch (err) {
      setStatus("gagal");
      setPesanError(
        err instanceof Error ? err.message : "Analisis gagal dijalankan",
      );
    }
  }, []);

  return (
    <section id="demo" className="demo-section demo-section--crosshair">
      <div className="demo-header">
        <h2 className="font-display text-h2">
          Live <em>side-by-side</em> demo
        </h2>
        <p className="demo-desc">
          Approved spec · agent output · drift report — satu layar, tanpa upload.
        </p>
      </div>

      <div className="demo-window">
        <header className="demo-window-bar" aria-hidden="true">
          <div className="panel-chrome-dots">
            <span className="chrome-dot chrome-dot--merah" />
            <span className="chrome-dot chrome-dot--kuning" />
            <span className="chrome-dot chrome-dot--hijau" />
          </div>
          <span className="demo-window-title font-mono">
            specdrift — naive-agent analysis
          </span>
        </header>

        <div className="demo-grid">
        <PanelKode
          judul="Approved Spec"
          subjudul="samples/approved-spec/requirements.md"
          konten={KONTEN_SPEC}
          bahasa="markdown"
        />

        <PanelKode
          judul="Agent Output"
          subjudul="samples/naive-agent-repo"
          konten={KONTEN_KODE}
          bahasa="python"
          sedangScan={status === "memuat"}
          badge={`Tests: ${ESTIMASI_TES}`}
          kelasBadge="badge-pass"
        />

        <div className="panel-kode panel-laporan">
          <header className="panel-header panel-header--chrome">
            <div className="panel-chrome-dots" aria-hidden="true">
              <span className="chrome-dot chrome-dot--merah" />
              <span className="chrome-dot chrome-dot--kuning" />
              <span className="chrome-dot chrome-dot--hijau" />
            </div>
            <div className="panel-header-konten">
              <h3 className="panel-title">SpecDrift Report</h3>
              <p className="panel-subtitle">
                {laporan
                  ? `${laporan.duration_ms}ms · ${laporan.metode}`
                  : "Klik Run untuk analisis live"}
              </p>
            </div>
            <PenghitungFidelitas
              nilaiTarget={skorFidelitas}
              sedangAnimasi={sedangAnimasi}
            />
          </header>

          <div className="panel-body">
            {status === "gagal" && (
              <p className="pesan-error" role="alert">
                {pesanError}
              </p>
            )}

            {(status === "idle" || status === "memuat") && (
              <ul className="drift-list drift-placeholder">
                {DRIFT_STATIS.map((drift) => (
                  <li key={drift.requirement_id} className="drift-item muted">
                    <span className="drift-id">{drift.requirement_id}</span>
                    <span className="drift-severity drift-critical">
                      CRITICAL
                    </span>
                    <p className="drift-detail opacity-40">
                      {drift.spec_mengatakan}
                    </p>
                  </li>
                ))}
              </ul>
            )}

            {status === "selesai" && laporan && (
              <ul className="drift-list">
                {daftarDrift.map((drift) => (
                  <li
                    key={drift.requirement_id}
                    className={`drift-item ${kelasSeverity(drift.severity)} ${
                      driftTerhighlight.includes(drift.requirement_id)
                        ? "drift-pulse drift-muncul"
                        : "opacity-50"
                    }`}
                  >
                    <div className="drift-row">
                      <span className="drift-id">{drift.requirement_id}</span>
                      <span
                        className={`drift-severity ${kelasSeverity(drift.severity)}`}
                      >
                        {labelSeverity(drift.severity)}
                      </span>
                      <span className="drift-confidence font-mono">
                        {(drift.confidence * 100).toFixed(0)}%
                      </span>
                    </div>
                    <p className="drift-detail">
                      <strong>Spec:</strong> {drift.spec_mengatakan}
                    </p>
                    <p className="drift-detail">
                      <strong>Code:</strong> {drift.kode_menunjukkan}
                    </p>
                    {drift.berkas_terkait.length > 0 && (
                      <p className="drift-files font-mono">
                        {drift.berkas_terkait.join(", ")}
                      </p>
                    )}
                  </li>
                ))}
              </ul>
            )}

            {status === "selesai" && (
              <p className="banner-ship">
                Tests: {ESTIMASI_TES} — Would you ship this?
              </p>
            )}
          </div>
        </div>
        </div>
      </div>

      <div className="demo-actions">
        <button
          type="button"
          className="btn-run"
          onClick={jalankan}
          disabled={status === "memuat"}
        >
          {status === "memuat" ? (
            <>
              <span className="btn-spinner" aria-hidden="true" />
              Scanning…
            </>
          ) : (
            "▶ Run SpecDrift"
          )}
        </button>
        {laporan && (
          <span className="demo-meta font-mono">
            {laporan.requirements_matched}/{laporan.requirements_checked}{" "}
            requirements matched
          </span>
        )}
      </div>
    </section>
  );
}
