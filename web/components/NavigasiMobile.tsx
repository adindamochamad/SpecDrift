"use client";

import { useState } from "react";

const TAUTAN_NAV = [
  { href: "#demo", label: "Demo" },
  { href: "#how-it-works", label: "How it works" },
  { href: "https://github.com/adindamochamad/SpecDrift", label: "GitHub", eksternal: true },
  { href: "#demo", label: "Run comparison", cta: true },
] as const;

export function NavigasiMobile() {
  const [menuTerbuka, setMenuTerbuka] = useState(false);

  return (
    <>
      <button
        type="button"
        className="nav-toggle"
        aria-expanded={menuTerbuka}
        aria-controls="nav-mobile"
        aria-label={menuTerbuka ? "Tutup menu" : "Buka menu"}
        onClick={() => setMenuTerbuka((sebelumnya) => !sebelumnya)}
      >
        <span className={`nav-toggle-bar ${menuTerbuka ? "nav-toggle-bar--aktif" : ""}`} />
      </button>

      {menuTerbuka && (
        <nav id="nav-mobile" className="nav-mobile" aria-label="Navigasi mobile">
          {TAUTAN_NAV.map((tautan) => (
            <a
              key={tautan.href}
              href={tautan.href}
              className={`nav-mobile-link ${"cta" in tautan && tautan.cta ? "nav-mobile-link--cta" : ""}`}
              target={"eksternal" in tautan && tautan.eksternal ? "_blank" : undefined}
              rel={"eksternal" in tautan && tautan.eksternal ? "noopener noreferrer" : undefined}
              onClick={() => setMenuTerbuka(false)}
            >
              {tautan.label}
            </a>
          ))}
        </nav>
      )}
    </>
  );
}
