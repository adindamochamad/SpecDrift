"use client";

import { useEffect, useRef, useState, type ReactNode } from "react";

interface PropsKomponenMuncul {
  children: ReactNode;
  kelasTambahan?: string;
  penundaanMs?: number;
}

/** Animasi fade-up saat elemen masuk viewport — pola Linear scroll reveal */
export function KomponenMuncul({
  children,
  kelasTambahan = "",
  penundaanMs = 0,
}: PropsKomponenMuncul) {
  const ref = useRef<HTMLDivElement>(null);
  const [terlihat, setTerlihat] = useState(false);

  useEffect(() => {
    const elemen = ref.current;
    if (!elemen) return;

    const pengamat = new IntersectionObserver(
      ([entri]) => {
        if (entri.isIntersecting) {
          setTerlihat(true);
          pengamat.disconnect();
        }
      },
      { threshold: 0.12, rootMargin: "0px 0px -40px 0px" },
    );

    pengamat.observe(elemen);
    return () => pengamat.disconnect();
  }, []);

  return (
    <div
      ref={ref}
      className={`muncul-scroll ${terlihat ? "muncul-scroll--aktif" : ""} ${kelasTambahan}`}
      style={{ transitionDelay: `${penundaanMs}ms` }}
    >
      {children}
    </div>
  );
}
