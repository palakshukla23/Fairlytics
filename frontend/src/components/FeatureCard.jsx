import React from 'react';

const FEATURES_DATA = [
  {
    icon: '📊',
    title: 'Smart Price Comparison',
    description: 'Compare real-time prices across multiple marketplaces in one single, unified intelligence view.',
    tag: 'Comparison',
  },
  {
    icon: '🛡️',
    title: 'Discount Authenticity',
    description: 'Identify potentially misleading discounts and inflated reference prices that mask artificial markups.',
    tag: 'Authenticity',
  },
  {
    icon: '⚖️',
    title: 'Fairness Score',
    description: 'Understand seller pricing decisions through an algorithmic, explainable transparency signal.',
    tag: 'Transparency',
  },
  {
    icon: '🔍',
    title: 'Evidence-Based Insights',
    description: 'See the mathematical pricing evidence behind Genuine, Suspicious, or review recommendations.',
    tag: 'Explainable AI',
  },
];

export default function FeatureCard() {
  return (
    <section className="features-section-wrapper">
      <div className="container">
        <div className="section-header-center">
          <span className="section-pill-tag">Core Value</span>
          <h2 className="section-title-large">Why Fairlytics?</h2>
          <p className="section-subtitle-text">
            Built on algorithmic dynamic pricing intelligence and mathematical discount validation.
          </p>
        </div>

        <div className="features-grid">
          {FEATURES_DATA.map((feat, idx) => (
            <div key={idx} className="feature-value-card">
              <div className="feature-card-header">
                <div className="feature-icon-avatar">{feat.icon}</div>
                <span className="feature-tag-badge">{feat.tag}</span>
              </div>
              <h3 className="feature-card-title">{feat.title}</h3>
              <p className="feature-card-description">{feat.description}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
