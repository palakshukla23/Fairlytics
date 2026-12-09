import React from 'react';

const STEPS_DATA = [
  {
    step: '01',
    title: 'Collect',
    desc: 'Product, price, competitor listings, and marketplace catalog data are ingested.',
    icon: '📥',
  },
  {
    step: '02',
    title: 'Analyze',
    desc: 'Fairlytics dynamically computes reference baseline metrics and price multiples.',
    icon: '⚙️',
  },
  {
    step: '03',
    title: 'Validate',
    desc: 'The system validates discount authenticity and flags artificial MRP inflation.',
    icon: '🛡️',
  },
  {
    step: '04',
    title: 'Explain',
    desc: 'Transparent pricing signals and optimal genuine deals are clearly presented.',
    icon: '✨',
  },
];

export default function HowItWorks() {
  return (
    <section className="how-it-works-section">
      <div className="container">
        <div className="section-header-center">
          <span className="section-pill-tag">Process Pipeline</span>
          <h2 className="section-title-large">How Fairlytics Works</h2>
          <p className="section-subtitle-text">
            From raw platform listings to verified authenticity intelligence in four clear steps.
          </p>
        </div>

        <div className="pipeline-steps-grid">
          {STEPS_DATA.map((item, idx) => (
            <div key={item.step} className="pipeline-step-card">
              <div className="step-number-badge">{item.step}</div>
              <div className="step-icon-circle">{item.icon}</div>
              <h3 className="step-title">{item.title}</h3>
              <p className="step-description">{item.desc}</p>
              {idx < STEPS_DATA.length - 1 && <div className="step-connector-arrow">&rarr;</div>}
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
