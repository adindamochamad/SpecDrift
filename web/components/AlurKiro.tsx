import Image from "next/image";

const TAHAP_KIRO = [
  {
    fase: "Plan",
    judul: "Write the plan first",
    deskripsi:
      "Before writing code, we wrote down exactly what SpecDrift should do — features, rules, and how to know it works.",
    gambar: "/kiro/kiro-02-spec-file.png",
    alt: "Screenshot of the project requirements document",
  },
  {
    fase: "Build",
    judul: "Let Kiro build from the plan",
    deskripsi:
      "Kiro turned that plan into working code — the core engine that reads requirements and compares them to real files.",
    gambar: "/kiro/kiro-04-engine-gen.png",
    alt: "Screenshot of code generated from the requirements",
  },
  {
    fase: "Check",
    judul: "SpecDrift checks itself",
    deskripsi:
      "We ran SpecDrift on its own project. It scored 100% — proof that the plan and the product stayed aligned.",
    gambar: "/kiro/kiro-06-dogfood.png",
    alt: "Screenshot showing SpecDrift scoring itself at 100% match",
  },
  {
    fase: "Ship",
    judul: "Ship with proof",
    deskripsi:
      "The demo, command-line tool, and API all match the original plan — ready to show judges and teammates.",
    gambar: "/kiro/kiro-08-demo.png",
    alt: "Screenshot of the live demo comparing plan, code, and results",
  },
] as const;

export function AlurKiro() {
  return (
    <section id="kiro" className="section-kiro">
      <div className="section-inner">
        <header className="section-header">
          <p className="section-eyebrow font-mono">Built with Kiro</p>
          <h2 className="font-display text-h2">
            Plan first, <em>then</em> build
          </h2>
          <p className="section-desc">
            SpecDrift was built the way it teaches: write the plan, build to the
            plan, then verify nothing drifted along the way.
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
