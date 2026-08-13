const TANPA_SPECDRIFT = [
  "You ship because tests are green and everyone feels safe",
  "Problems show up later — in review, staging, or production",
  "You scramble to fix, explain, and rebuild trust",
  "The AI keeps delivering work that misses the brief",
] as const;

const DENGAN_SPECDRIFT = [
  "You check the plan against the code before merging",
  "Mismatches are caught early, with clear evidence",
  "You fix the brief before it becomes a fire drill",
  "What ships is closer to what you actually agreed on",
] as const;

export function DampakPerbandingan() {
  return (
    <section id="impact" className="section-dampak">
      <div className="section-inner">
        <header className="section-header section-header--asymmetric">
          <p className="section-eyebrow font-mono">Why it matters</p>
          <h2 className="font-display text-h2">
            Passing tests aren&apos;t the same as <em>keeping your word</em>
          </h2>
          <p className="section-desc">
            Tests ask &ldquo;does it break?&rdquo; SpecDrift asks &ldquo;is this
            what we said we&apos;d build?&rdquo;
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
                  <span className="dampak-tanda font-mono" aria-hidden="true">
                    −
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
                  <span className="dampak-tanda font-mono" aria-hidden="true">
                    +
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
