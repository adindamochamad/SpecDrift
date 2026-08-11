import Image from "next/image";

const TAHAP_KIRO = [
  {
    fase: "Ready",
    judul: "Spec first",
    deskripsi:
      "MVP defined in .kiro/specs/specdrift-mvp.md — requirements, constraints, and acceptance criteria before any code.",
    gambar: "/kiro/kiro-02-spec-file.png",
    alt: "SpecDrift MVP specification file with 10 engine requirements",
  },
  {
    fase: "Build",
    judul: "Kiro implement",
    deskripsi:
      "Spec-to-code generates parser, scanner, and differ modules. Iterate with test failures fed back to Kiro.",
    gambar: "/kiro/kiro-04-engine-gen.png",
    alt: "Kiro spec-to-code generating engine modules from requirements",
  },
  {
    fase: "Verify",
    judul: "SpecDrift check",
    deskripsi:
      "Dogfood with --self: analyze SpecDrift against its own spec. Fidelity score proves spec-driven loop works.",
    gambar: "/kiro/kiro-06-dogfood.png",
    alt: "Terminal output showing specdrift analyze --self with 100% fidelity",
  },
  {
    fase: "Ship",
    judul: "Ship with confidence",
    deskripsi:
      "Demo panel, CLI, and API — all verified against approved requirements. Ready for hackathon judges.",
    gambar: "/kiro/kiro-08-demo.png",
    alt: "Side-by-side demo showing spec, code, and drift report at 61% fidelity",
  },
] as const;

export function AlurKiro() {
  return (
    <section id="kiro" className="section-kiro">
      <div className="section-inner">
        <header className="section-header">
          <p className="section-eyebrow font-mono">Built with Kiro</p>
          <h2 className="font-display text-h2">
            Spec-driven <em>loop</em>
          </h2>
          <p className="section-desc">
            Ready → Spec → Ship — SpecDrift is the meta-manifestation of Kiro
            workflow: we verify our own spec fidelity.
          </p>
        </header>

        <div className="kiro-timeline">
          {TAHAP_KIRO.map((tahap, indeks) => (
            <article key={tahap.fase} className="kiro-tahap">
              <div className="kiro-tahap-marker">
                <span className="kiro-tahap-nomor font-mono">{indeks + 1}</span>
                {indeks < TAHAP_KIRO.length - 1 && (
                  <span className="kiro-tahap-garis" aria-hidden="true" />
                )}
              </div>

              <div className="kiro-tahap-konten">
                <span className="kiro-fase font-mono">{tahap.fase}</span>
                <h3 className="kiro-judul">{tahap.judul}</h3>
                <p className="kiro-deskripsi">{tahap.deskripsi}</p>

                <div className="kiro-screenshot">
                  <Image
                    src={tahap.gambar}
                    alt={tahap.alt}
                    width={720}
                    height={400}
                    className="kiro-screenshot-img"
                    loading="lazy"
                  />
                </div>
              </div>
            </article>
          ))}
        </div>
      </div>
    </section>
  );
}
