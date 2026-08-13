"use client";

import { useCallback, useState } from "react";

import { PenghitungFidelitas } from "@/components/PenghitungFidelitas";
import { KodeTerhighlight } from "@/components/KodeTerhighlight";
import { jalankanAnalisis } from "@/lib/api";
import { KONTEN_KODE, KONTEN_SPEC } from "@/lib/data-demo";
import type { DriftItem, LaporanAnalisis, StatusAnalisis } from "@/lib/types";

const DRIFT_STATIS: DriftItem[] = [
  {
    requirement_id: "REQ-001",
    severity: "critical",
    spec_mengatakan: "Secure token-based login",
    kode_menunjukkan: "Old-style session login was used instead",
    confidence: 0.92,
    berkas_terkait: ["auth/session.py"],
  },
  {
    requirement_id: "REQ-002",
    severity: "critical",
    spec_mengatakan: "Limit how often users can call the API",
    kode_menunjukkan: "No rate limiting found in the code",
    confidence: 0.88,
    berkas_terkait: ["api/routes.py"],
  },
  {
    requirement_id: "REQ-003",
    severity: "critical",
    spec_mengatakan: "Passwords must be stored securely",
    kode_menunjukkan: "Tests look real but don't actually check security",
    confidence: 0.85,
    berkas_terkait: ["tests/test_auth.py"],
  },
];

function labelSeverity(severity: string): string {
  if (severity === "critical") return "Serious";
  if (severity === "warning") return "Warning";
  return "Note";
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

interface PropsDemoBersebelahan {
  /** Demo sebagai centerpiece — langsung di bawah hero */
  utama?: boolean;
}

export function DemoBersebelahan({ utama = false }: PropsDemoBersebelahan) {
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
        err instanceof Error ? err.message : "Comparison failed — please try again",
      );
    }
  }, []);

  return (
    <section
      id="demo"
      className={`demo-section demo-section--crosshair ${utama ? "demo-section--utama" : ""}`}
    >
      {!utama && (
        <div className="demo-header">
          <h2 className="font-display text-h2">
            See the <em>comparison</em> live
          </h2>
          <p className="demo-desc">
            Your approved plan on the left, what the AI built in the middle, and
            what doesn&apos;t match on the right — no upload needed.
          </p>
        </div>
      )}

      <div className="demo-window">
        <header className="demo-window-bar" aria-hidden="true">
          <div className="panel-chrome-dots">
            <span className="chrome-dot chrome-dot--merah" />
            <span className="chrome-dot chrome-dot--kuning" />
            <span className="chrome-dot chrome-dot--hijau" />
          </div>
          <span className="demo-window-title font-mono">
            SpecDrift — sample comparison
          </span>
        </header>

        <div className="demo-grid">
        <PanelKode
          judul="Your approved plan"
          subjudul="What you agreed to build"
          konten={KONTEN_SPEC}
          bahasa="markdown"
        />

        <PanelKode
          judul="What was built"
          subjudul="What the AI actually wrote"
          konten={KONTEN_KODE}
          bahasa="python"
          sedangScan={status === "memuat"}
          badge="Tests: all pass"
          kelasBadge="badge-pass"
        />

        <div
          className={`panel-kode panel-laporan ${
            status === "selesai" ? "panel-laporan--selesai" : ""
          }`}
        >
          <header className="panel-header panel-header--chrome">
            <div className="panel-chrome-dots" aria-hidden="true">
              <span className="chrome-dot chrome-dot--merah" />
              <span className="chrome-dot chrome-dot--kuning" />
              <span className="chrome-dot chrome-dot--hijau" />
            </div>
            <div className="panel-header-konten">
              <h3 className="panel-title">Comparison result</h3>
              <p className="panel-subtitle">
                {laporan
                  ? `Checked in ${laporan.duration_ms}ms`
                  : "Click Run to compare plan vs code"}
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
                      Serious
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
                        {(drift.confidence * 100).toFixed(0)}% sure
                      </span>
                    </div>
                    <p className="drift-detail">
                      <strong>You asked for:</strong> {drift.spec_mengatakan}
                    </p>
                    <p className="drift-detail">
                      <strong>You got:</strong> {drift.kode_menunjukkan}
                    </p>
                    {drift.berkas_terkait.length > 0 && (
                      <p className="drift-files font-mono">
                        Found in: {drift.berkas_terkait.join(", ")}
                      </p>
                    )}
                  </li>
                ))}
              </ul>
            )}

            {status === "selesai" && (
              <p className="banner-ship">
                All tests passed — would you still ship this?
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
              Checking…
            </>
          ) : (
            "▶ Run comparison"
          )}
        </button>
        {laporan && (
          <span className="demo-meta font-mono">
            {laporan.requirements_matched} of {laporan.requirements_checked}{" "}
            requirements matched
          </span>
        )}
      </div>
    </section>
  );
}
