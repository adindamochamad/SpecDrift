"use client";

import dynamic from "next/dynamic";

import { FallbackHeroSvg } from "@/components/FallbackHeroSvg";

const SpecDriftScene = dynamic(
  () =>
    import("@/components/SpecDriftScene").then((mod) => mod.SpecDriftScene),
  { ssr: false },
);

interface PropsBagianHero {
  /** Hero ringkas — demo langsung di bawah, tanpa full viewport */
  ringkas?: boolean;
}

export function BagianHero({ ringkas = true }: PropsBagianHero) {
  return (
    <section className={`hero ${ringkas ? "hero--ringkas" : ""}`}>
      {!ringkas && (
        <>
          <div className="hero-mesh" aria-hidden="true">
            <div className="hero-mesh-blob hero-mesh-blob--red" />
            <div className="hero-mesh-grid" />
            <div className="hero-drift-line" aria-hidden="true" />
          </div>
          <SpecDriftScene />
          <FallbackHeroSvg />
        </>
      )}

      <div className="hero-inner hero-inner--masuk">
        <p className="hero-eyebrow font-mono hero-masuk hero-masuk--1">
          For teams using AI to write code
        </p>

        <h1 className="hero-headline hero-masuk hero-masuk--2">
          Your agent <em>shipped.</em>
          <br />
          Your plan didn&apos;t.
        </h1>

        <p className="hero-sub hero-masuk hero-masuk--3">
          {ringkas
            ? "Scroll down — the live comparison is right below. Every test passes. The match score does not."
            : "SpecDrift checks whether the finished code still matches what you approved — even when every automated test passes."}
        </p>

        {!ringkas && (
          <>
            <div className="hero-stats hero-stats--glass hero-masuk hero-masuk--4">
              <div className="stat">
                <span className="stat-label">Tests</span>
                <span className="stat-value stat-pass">All pass</span>
              </div>
              <div className="stat stat-divider" aria-hidden="true" />
              <div className="stat">
                <span className="stat-label">Matches your plan</span>
                <span className="stat-value stat-fail">61%</span>
              </div>
              <div className="stat stat-divider" aria-hidden="true" />
              <div className="stat">
                <span className="stat-label">Problems found</span>
                <span className="stat-value stat-fail">3 serious</span>
              </div>
            </div>

            <div className="hero-aksi hero-masuk hero-masuk--5">
              <a href="#demo" className="btn-hero">
                Try the demo
              </a>
              <a
                href="https://github.com/adindamochamad/SpecDrift"
                target="_blank"
                rel="noopener noreferrer"
                className="btn-hero-ghost"
              >
                View source code
              </a>
            </div>
          </>
        )}

        {ringkas && (
          <a href="#demo" className="hero-scroll-hint font-mono hero-masuk hero-masuk--4">
            See the live comparison ↓
          </a>
        )}
      </div>
    </section>
  );
}
