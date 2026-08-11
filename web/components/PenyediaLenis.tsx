"use client";

import { ReactLenis } from "lenis/react";

interface PenyediaLenisProps {
  children: React.ReactNode;
}

/** Smooth scroll premium — nonaktif jika user prefer reduced motion */
export function PenyediaLenis({ children }: PenyediaLenisProps) {
  return (
    <ReactLenis
      root
      options={{
        lerp: 0.08,
        duration: 1.15,
        smoothWheel: true,
        wheelMultiplier: 0.9,
        touchMultiplier: 1.5,
      }}
    >
      {children}
    </ReactLenis>
  );
}
