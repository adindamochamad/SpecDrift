/** Penjelasan editorial — menggantikan bento grid 3 kartu */
export function PenjelasanSingkat() {
  return (
    <section id="how-it-works" className="section-penjelasan">
      <div className="section-inner section-inner--offset">
        <header className="section-header section-header--asymmetric">
          <p className="section-eyebrow font-mono">Behind the demo</p>
          <h2 className="font-display text-h2">
            It reads your plan, checks the files, and tells you what{" "}
            <em>doesn&apos;t line up</em>
          </h2>
        </header>

        <div className="penjelasan-isi">
          <p className="penjelasan-paragraf">
            You approve a written plan — what must be built and what must not.
            SpecDrift compares that plan to the actual project files and gives
            you a match score from 0 to 100, plus a plain list of mismatches.
          </p>
          <p className="penjelasan-paragraf">
            It does not run your tests and does not call any AI while you browse.
            The live comparison above uses a sample project where every test passes
            — but three serious gaps remain.
          </p>

          <ol className="penjelasan-langkah">
            <li>
              <span className="penjelasan-nomor font-mono">01</span>
              <span>
                <strong>Read the plan</strong> — requirements you signed off on
              </span>
            </li>
            <li>
              <span className="penjelasan-nomor font-mono">02</span>
              <span>
                <strong>Check the files</strong> — what was actually written
              </span>
            </li>
            <li>
              <span className="penjelasan-nomor font-mono">03</span>
              <span>
                <strong>Show the gaps</strong> — score, severity, where to look
              </span>
            </li>
          </ol>
        </div>
      </div>
    </section>
  );
}
