const LANGKAH_KERJA = [
  {
    nomor: "01",
    judul: "Parse",
    deskripsi:
      "Extract MUST, PROHIBITED, and structured requirements from your approved spec — .kiro/specs/, markdown, or requirements files.",
    ikon: "◈",
    kelas: "bento-parse",
    besar: true,
    mini: "REQ-001 · MUST use JWT\nREQ-002 · PROHIBITED plaintext",
  },
  {
    nomor: "02",
    judul: "Scan",
    deskripsi:
      "Walk the codebase, index keywords, and match evidence files against each requirement without running tests.",
    ikon: "◎",
    kelas: "bento-scan",
    besar: false,
    mini: "auth/session.py\napi/routes.py\n+ 12 files indexed",
  },
  {
    nomor: "03",
    judul: "Report",
    deskripsi:
      "Score spec fidelity 0–100, list divergences with severity, confidence, and file paths — independent of test pass rate.",
    ikon: "◉",
    kelas: "bento-report",
    besar: false,
    mini: "Fidelity: 61%\n3 CRITICAL drifts",
  },
] as const;

export function CaraKerja() {
  return (
    <section id="how-it-works" className="section-cara-kerja">
      <div className="section-inner">
        <header className="section-header">
          <p className="section-eyebrow font-mono">How it works</p>
          <h2 className="font-display text-h2">
            Three steps from <em>spec</em> to proof
          </h2>
          <p className="section-desc">
            Static analysis only — no API keys, no LLM calls at runtime. Parse,
            scan, report in milliseconds.
          </p>
        </header>

        <div className="bento-grid bento-grid--asymmetric">
          {LANGKAH_KERJA.map((langkah) => (
            <article
              key={langkah.nomor}
              className={`bento-card ${langkah.kelas} ${langkah.besar ? "bento-card--besar" : ""}`}
            >
              <div className="bento-card-top">
                <span className="bento-ikon" aria-hidden="true">
                  {langkah.ikon}
                </span>
                <span className="bento-nomor font-mono">{langkah.nomor}</span>
              </div>
              <h3 className="bento-judul">{langkah.judul}</h3>
              <p className="bento-deskripsi">{langkah.deskripsi}</p>
              <pre className="bento-mini font-mono" aria-hidden="true">
                {langkah.mini}
              </pre>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
