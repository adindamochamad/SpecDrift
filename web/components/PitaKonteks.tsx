/** Satu strip ringkas: konteks masalah + trust — menggantikan dua pita terpisah */
export function PitaKonteks() {
  return (
    <section className="pita-konteks" aria-label="Context">
      <div className="pita-konteks-inner">
        <p className="pita-konteks-masalah">
          <span className="pita-konteks-label font-mono">The gap</span>
          Every test can pass while only{" "}
          <strong className="pita-konteks-angka">61%</strong> of the work matches
          your approved plan.
        </p>
        <p className="pita-konteks-trust font-mono">
          No signup · runs locally · free & open source
        </p>
      </div>
    </section>
  );
}
