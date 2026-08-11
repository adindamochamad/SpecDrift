/** Strip peringatan sebelum demo — pola Semgrep "catch before ship" */
export function PitaMasalah() {
  return (
    <section className="pita-masalah" aria-label="The problem">
      <div className="pita-masalah-inner">
        <span className="pita-masalah-ikon" aria-hidden="true">
          ⚠
        </span>
        <p className="pita-masalah-teks">
          <strong>12/12 tests pass.</strong> Spec fidelity:{" "}
          <span className="pita-masalah-merah">61%</span>. Your agent shipped
          confidently — your spec didn&apos;t.
        </p>
        <a href="#demo" className="pita-masalah-cta font-mono">
          See the drift →
        </a>
      </div>
    </section>
  );
}
