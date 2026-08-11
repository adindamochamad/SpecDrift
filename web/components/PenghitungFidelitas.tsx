"use client";

import { useEffect, useRef, useState } from "react";

interface PropsPenghitungFidelitas {
  nilaiTarget: number;
  sedangAnimasi: boolean;
  className?: string;
}

/** Animasi counter 0 → nilai target dengan ease-out expo */
export function PenghitungFidelitas({
  nilaiTarget,
  sedangAnimasi,
  className = "",
}: PropsPenghitungFidelitas) {
  const [nilaiTampil, setNilaiTampil] = useState(0);
  const frameRef = useRef<number | null>(null);

  useEffect(() => {
    if (!sedangAnimasi) {
      setNilaiTampil(0);
      return;
    }

    const durasiMs = 800;
    const waktuMulai = performance.now();

    const langkah = (waktuSekarang: number) => {
      const progres = Math.min((waktuSekarang - waktuMulai) / durasiMs, 1);
      // ease-out expo: 1 - 2^(-10t)
      const eased = progres === 1 ? 1 : 1 - Math.pow(2, -10 * progres);
      setNilaiTampil(Math.round(eased * nilaiTarget));

      if (progres < 1) {
        frameRef.current = requestAnimationFrame(langkah);
      }
    };

    frameRef.current = requestAnimationFrame(langkah);

    return () => {
      if (frameRef.current !== null) {
        cancelAnimationFrame(frameRef.current);
      }
    };
  }, [sedangAnimasi, nilaiTarget]);

  const warnaSkor =
    nilaiTampil >= 85
      ? "var(--accent-green)"
      : nilaiTampil >= 70
        ? "var(--accent-amber)"
        : "var(--accent-red)";

  return (
    <div className={`fidelity-counter ${className}`}>
      <span className="fidelity-label">Spec Fidelity</span>
      <span
        className="fidelity-value font-mono tabular-nums"
        style={{ color: sedangAnimasi || nilaiTampil > 0 ? warnaSkor : "var(--text-secondary)" }}
      >
        {sedangAnimasi || nilaiTampil > 0 ? `${nilaiTampil}%` : "—"}
      </span>
    </div>
  );
}
