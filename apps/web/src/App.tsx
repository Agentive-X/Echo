import { useState } from "react";
import { fetchSyntheticCampaign } from "./api";
import type { DemoCampaign } from "./types";

export default function App() {
  const [campaign, setCampaign] = useState<DemoCampaign | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  async function loadCampaign() {
    setError(null);
    setCampaign(null);
    setIsLoading(true);
    try {
      setCampaign(await fetchSyntheticCampaign());
    } catch (caught) {
      setError(
        caught instanceof Error
          ? caught.message
          : "The synthetic campaign could not be loaded.",
      );
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="page-shell">
      <header className="hero">
        <p className="eyebrow">AGENTIVEX · ECHO</p>
        <h1>One idea. A campaign draft to review.</h1>
        <p className="hero-copy">
          Echo's product direction is brand-aware marketing support. This
          prototype previews a fixed, generic sample without connecting to
          channels or publishing anything.
        </p>
      </header>

      <aside className="safety-notice" role="note">
        <strong>Synthetic example only.</strong> It is not based on a real
        brand, customer, product, or approved product facts. Verify claims and
        obtain authorization before using any future marketing draft.
      </aside>

      <section className="demo-panel" aria-labelledby="demo-title">
        <div className="panel-heading">
          <div>
            <p className="eyebrow">LOCAL PROTOTYPE</p>
            <h2 id="demo-title">Preview a campaign draft</h2>
            <p>
              The API returns one fixed example. No brand inputs, customer
              lists, AI services, channel connectors, or publishing actions are
              available.
            </p>
          </div>
          <span className="draft-badge">DRAFT ONLY</span>
        </div>
        <button
          className="button-primary"
          type="button"
          onClick={loadCampaign}
          disabled={isLoading}
        >
          {isLoading ? "Loading example..." : "Load synthetic campaign"}
        </button>
      </section>

      {error && (
        <p className="error-message" role="alert">
          {error}
        </p>
      )}

      {campaign && (
        <section
          className="campaign-preview"
          aria-labelledby="campaign-title"
          aria-live="polite"
        >
          <div className="campaign-heading">
            <div>
              <p className="eyebrow">{campaign.demo_id}</p>
              <h2 id="campaign-title">{campaign.campaign_label}</h2>
              <p className="brand-label">{campaign.brand_label}</p>
            </div>
            <span className="draft-badge">UNPUBLISHED</span>
          </div>
          <div className="campaign-sections">
            {campaign.sections.map((section) => (
              <article className="campaign-section" key={section.heading}>
                <h3>{section.heading}</h3>
                <p>{section.text}</p>
              </article>
            ))}
          </div>
          <h3>Limitations</h3>
          <ul className="limitations">
            {campaign.limitations.map((limitation) => (
              <li key={limitation}>{limitation}</li>
            ))}
          </ul>
        </section>
      )}

      <footer>
        <p>
          This prototype does not create channel-ready content or publish.
          Human review and explicit channel authorization are required for any
          future external use.
        </p>
      </footer>
    </main>
  );
}
