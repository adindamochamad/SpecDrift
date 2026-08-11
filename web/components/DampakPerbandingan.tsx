const TANPA_SPECDRIFT = [
  "Ship on green CI — tests pass, confidence high",
  "Discover drift in production or during review",
  "Rollback, hotfix, and explain to stakeholders",
  "Agent keeps shipping wrong implementations",
] as const;

const DENGAN_SPECDRIFT = [
  "Fidelity gate before merge — spec vs code checked",
  "Catch drift pre-ship with evidence and severity",
  "Fix requirements before they become incidents",
  "Agent output verified against approved spec",
] as const;

export function DampakPerbandingan() {
  return (
    <section id="impact" className="section-dampak">
      <div className="section-inner">
        <header className="section-header section-header--asymmetric">
          <p className="section-eyebrow font-mono">Impact</p>
          <h2 className="font-display text-h2">
            Green tests don&apos;t mean <em>spec match</em>
          </h2>
          <p className="section-desc">
            SpecDrift closes the gap between &ldquo;all tests pass&rdquo; and
            &ldquo;matches what we approved.&rdquo;
          </p>
        </header>

        <div className="dampak-grid">
          <article className="dampak-panel dampak-panel--tanpa">
            <header className="dampak-header">
              <span className="dampak-badge dampak-badge--merah font-mono">
                Without SpecDrift
              </span>
            </header>
            <ul className="dampak-lista">
              {TANPA_SPECDRIFT.map((item) => (
                <li key={item} className="dampak-item dampak-item--negatif">
                  <span className="dampak-tanda" aria-hidden="true">
                    ✕
                  </span>
                  {item}
                </li>
              ))}
            </ul>
          </article>

          <div className="dampak-pemisah" aria-hidden="true">
            <span className="dampak-panah">→</span>
          </div>

          <article className="dampak-panel dampak-panel--dengan">
            <header className="dampak-header">
              <span className="dampak-badge dampak-badge--hijau font-mono">
                With SpecDrift
              </span>
            </header>
            <ul className="dampak-lista">
              {DENGAN_SPECDRIFT.map((item) => (
                <li key={item} className="dampak-item dampak-item--positif">
                  <span className="dampak-tanda" aria-hidden="true">
                    ✓
                  </span>
                  {item}
                </li>
              ))}
            </ul>
          </article>
        </div>
      </div>
    </section>
  );
}
