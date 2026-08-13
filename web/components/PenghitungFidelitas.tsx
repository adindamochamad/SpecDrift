"use client";

import { useEffect, useRef, useState } from "react";

interface PropsPenghitungFidelitas {
  nilaiTarget: number;
  sedangAnimasi: boolean;
  className?: string;
}

// Geometri ring — radius 22, keliling ~138.23
const RADIUS = 22;
const KELILING = 2 * Math.PI * RADIUS;

/** Animasi counter + ring gauge 0 → nilai target dengan ease-out expo */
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

    const durasiMs = 900;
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

  const aktif = sedangAnimasi || nilaiTampil > 0;

  const warnaSkor =
    nilaiTampil >= 85
      ? "var(--accent-green)"
      : nilaiTampil >= 70
        ? "var(--accent-amber)"
        : "var(--accent-red)";

  // Offset ring — makin tinggi skor, makin penuh
  const offset = KELILING - (nilaiTampil / 100) * KELILING;

  return (
    <div className={`fidelity-counter ${className}`}>
      <div className="fidelity-ring-wrap">
        <svg
          className="fidelity-ring"
          viewBox="0 0 52 52"
          width="100%"
          height="100%"
          aria-hidden="true"
        >
          <circle
            className="fidelity-ring-track"
            cx="26"
            cy="26"
            r={RADIUS}
          />
          <circle
            className="fidelity-ring-fill"
            cx="26"
            cy="26"
            r={RADIUS}
            style={{
              stroke: aktif ? warnaSkor : "var(--border-hairline)",
              strokeDasharray: KELILING,
              strokeDashoffset: aktif ? offset : KELILING,
            }}
          />
        </svg>
        <span
          className="fidelity-ring-value font-mono tabular-nums"
          style={{ color: aktif ? warnaSkor : "var(--text-secondary)" }}
        >
          {aktif ? nilaiTampil : "—"}
        </span>
      </div>
      <span className="fidelity-label">Match score</span>
    </div>
  );
}
