import React from 'react';

export default function FinalCTA({ onStartCompare }) {
  return (
    <section className="final-cta-section">
      <div className="container">
        <div className="final-cta-card">
          <div className="cta-sparkle-badge">🚀 Shop with Confidence</div>
          <h2 className="final-cta-title">Ready to find the real deal?</h2>
          <p className="final-cta-subtitle">
            Compare prices. Understand discounts. Shop smarter across 16+ marketplaces.
          </p>
          <button
            onClick={onStartCompare}
            className="btn btn-primary btn-large-cta"
          >
            <span>Start Comparing Deals &uarr;</span>
          </button>
        </div>
      </div>
    </section>
  );
}
