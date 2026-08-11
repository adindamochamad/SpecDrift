"use client";

import { useEffect, useState } from "react";

interface PenunjukSilangProps {
  /** ID elemen target yang memakai crosshair */
  idTarget: string;
}

/** Crosshair custom di area demo — signature micro-interaction */
export function PenunjukSilang({ idTarget }: PenunjukSilangProps) {
  const [aktif, setAktif] = useState(false);
  const [posisi, setPosisi] = useState({ x: 0, y: 0 });

  useEffect(() => {
    const target = document.getElementById(idTarget);
    if (!target) return;

    const mediaQuery = window.matchMedia("(pointer: fine)");
    if (!mediaQuery.matches) return;

    const saatMasuk = () => setAktif(true);
    const saatKeluar = () => setAktif(false);
    const saatGerak = (event: MouseEvent) => {
      setPosisi({ x: event.clientX, y: event.clientY });
    };

    target.addEventListener("mouseenter", saatMasuk);
    target.addEventListener("mouseleave", saatKeluar);
    target.addEventListener("mousemove", saatGerak);

    return () => {
      target.removeEventListener("mouseenter", saatMasuk);
      target.removeEventListener("mouseleave", saatKeluar);
      target.removeEventListener("mousemove", saatGerak);
    };
  }, [idTarget]);

  if (!aktif) return null;

  return (
    <div className="penunjuk-silang" aria-hidden="true">
      <span
        className="penunjuk-silang-garis penunjuk-silang-garis--horizontal"
        style={{ top: posisi.y }}
      />
      <span
        className="penunjuk-silang-garis penunjuk-silang-garis--vertikal"
        style={{ left: posisi.x }}
      />
      <span
        className="penunjuk-silang-titik"
        style={{ left: posisi.x, top: posisi.y }}
      />
    </div>
  );
}
