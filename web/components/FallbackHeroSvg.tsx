/** SVG statis untuk mobile / reduced-motion — konsep dokumen drift */
export function FallbackHeroSvg() {
  return (
    <svg
      className="hero-fallback-svg"
      viewBox="0 0 400 280"
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden="true"
    >
      <rect
        x="40"
        y="30"
        width="140"
        height="200"
        rx="4"
        stroke="#7C5CFC"
        strokeWidth="1.5"
        strokeOpacity="0.6"
      />
      {[50, 75, 100, 125, 150, 175, 200].map((y) => (
        <line
          key={`spec-${y}`}
          x1="55"
          y1={y}
          x2={y % 50 === 0 ? 155 : 130}
          y2={y}
          stroke="#7C5CFC"
          strokeWidth="1.5"
          strokeOpacity="0.5"
        />
      ))}

      <path
        d="M 180 120 Q 220 100 260 130 T 340 200"
        stroke="#FF3B30"
        strokeWidth="2"
        strokeDasharray="6 4"
        strokeOpacity="0.8"
      />

      <rect
        x="220"
        y="140"
        width="130"
        height="180"
        rx="4"
        stroke="#FF3B30"
        strokeWidth="1.5"
        strokeOpacity="0.5"
        transform="rotate(8 285 230)"
      />
      {[165, 190, 215, 240, 265].map((y, indeks) => (
        <line
          key={`drift-${y}`}
          x1={230 + indeks * 4}
          y1={y + indeks * 6}
          x2={320 - indeks * 8}
          y2={y + indeks * 10 + 5}
          stroke="#FF3B30"
          strokeWidth="1.5"
          strokeOpacity="0.4"
          transform={`rotate(${8 + indeks * 2} 285 230)`}
        />
      ))}

      {[0, 1, 2, 3, 4, 5].map((indeks) => (
        <circle
          key={`partikel-${indeks}`}
          cx={100 + indeks * 35}
          cy={120 + Math.sin(indeks) * 20}
          r="3"
          fill="#7C5CFC"
          fillOpacity={indeks > 2 ? 0.3 : 0.7}
        />
      ))}
    </svg>
  );
}
