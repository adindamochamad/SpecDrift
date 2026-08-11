const LABEL_KEPERCAYAAN = [
  "Static analysis",
  "No API keys",
  "No LLM at runtime",
  "Open source MIT",
  "Kiro spec-driven",
] as const;

/** Trust strip di bawah hero — pola Semgrep social proof minimal */
export function PitaKepercayaan() {
  return (
    <div className="pita-kepercayaan" aria-label="Trust indicators">
      <div className="pita-kepercayaan-inner">
        {LABEL_KEPERCAYAAN.map((label) => (
          <span key={label} className="pita-kepercayaan-item font-mono">
            <span className="pita-kepercayaan-dot" aria-hidden="true" />
            {label}
          </span>
        ))}
      </div>
    </div>
  );
}
