export function FooterSitus() {
  return (
    <footer className="site-footer">
      <div className="footer-brand">
        <span className="footer-logo font-mono">
          Spec<span>Drift</span>
        </span>
        <p className="footer-tagline">
          Checks whether AI-built code still matches what you approved.
        </p>
      </div>

      <div className="footer-links">
        <a
          href="https://github.com/adindamochamad/SpecDrift"
          target="_blank"
          rel="noopener noreferrer"
          className="footer-link"
        >
          GitHub
        </a>
        <a href="#demo" className="footer-link">
          Demo
        </a>
        <a href="#how-it-works" className="footer-link">
          How it works
        </a>
        <a href="#kiro" className="footer-link">
          How we built it
        </a>
      </div>

      <div className="footer-meta">
        <a
          href="https://kiro.dev"
          target="_blank"
          rel="noopener noreferrer"
          className="kiro-badge"
        >
          <span className="kiro-badge-dot" aria-hidden="true" />
          Built with Kiro
        </a>
        <span className="footer-separator" aria-hidden="true">
          ·
        </span>
        <span>MIT License</span>
        <span className="footer-separator" aria-hidden="true">
          ·
        </span>
        <span>Ready, Spec, Ship Hackathon 2026</span>
      </div>
    </footer>
  );
}
