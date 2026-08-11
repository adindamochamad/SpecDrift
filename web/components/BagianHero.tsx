"use client";

import dynamic from "next/dynamic";

import { FallbackHeroSvg } from "@/components/FallbackHeroSvg";

const SpecDriftScene = dynamic(
  () =>
    import("@/components/SpecDriftScene").then((mod) => mod.SpecDriftScene),
  { ssr: false },
);

export function BagianHero() {
  return (
    <section className="hero">
      <div className="hero-mesh" aria-hidden="true">
        <div className="hero-mesh-blob hero-mesh-blob--purple" />
        <div className="hero-mesh-blob hero-mesh-blob--blue" />
        <div className="hero-mesh-blob hero-mesh-blob--red" />
        <div className="hero-mesh-grid" />
      </div>

      <SpecDriftScene />
      <FallbackHeroSvg />

      <div className="hero-inner hero-inner--masuk">
        <p className="hero-eyebrow font-mono hero-masuk hero-masuk--1">
          Spec fidelity guard
        </p>

        <h1 className="hero-headline hero-masuk hero-masuk--2">
          Your agent <em>shipped.</em>
          <br />
          Your spec didn&apos;t.
        </h1>

        <p className="hero-sub hero-masuk hero-masuk--3">
          SpecDrift compares your approved specification against actual code
          and reports divergence that green CI cannot catch.
        </p>

        <div className="hero-stats hero-stats--glass hero-masuk hero-masuk--4">
          <div className="stat">
            <span className="stat-label">Tests</span>
            <span className="stat-value stat-pass">12/12 PASS</span>
          </div>
          <div className="stat stat-divider" aria-hidden="true" />
          <div className="stat">
            <span className="stat-label">Spec Fidelity</span>
            <span className="stat-value stat-fail">61%</span>
          </div>
          <div className="stat stat-divider" aria-hidden="true" />
          <div className="stat">
            <span className="stat-label">Drifts</span>
            <span className="stat-value stat-fail">3 CRITICAL</span>
          </div>
        </div>

        <div className="hero-aksi hero-masuk hero-masuk--5">
          <a href="#demo" className="btn-hero">
            Run Live Demo
          </a>
          <a
            href="https://github.com/adindamochamad/SpecDrift"
            target="_blank"
            rel="noopener noreferrer"
            className="btn-hero-ghost"
          >
            View on GitHub
          </a>
        </div>
      </div>
    </section>
  );
}
