import React from 'react';

export default function TrustSection({ onStartCompare }) {
  return (
    <section className="trust-transparency-section">
      <div className="container">
        <div className="trust-card-main">
          <div className="trust-content-side">
            <span className="section-pill-tag tag-trust">Transparency First</span>
            <h2 className="trust-heading">
              Don't just look at the discount. <br />
              <span className="text-gradient">Understand it.</span>
            </h2>
            <p className="trust-subtext">
              A large discount percentage does not always mean a better deal. Sellers frequently inflate the Maximum Retail Price (MRP) to make an ordinary price look like a massive flash sale.
            </p>
            <p className="trust-subtext">
              Fairlytics evaluates the mathematical multiple between listed MRP and actual selling price across multiple marketplaces, protecting consumers from deceptive markups.
            </p>
            <div style={{ marginTop: '1.75rem' }}>
              <button onClick={onStartCompare} className="btn btn-primary">
                Verify Your Next Purchase &rarr;
              </button>
            </div>
          </div>

          <div className="trust-graphic-side">
            <div className="deceptive-case-card">
              <div className="case-badge-pill">
                <span>⚠️</span>
                <span>Deceptive Discount Anatomy</span>
              </div>

              <div className="case-comparison-split">
                <div className="case-box illusion-box">
                  <div className="case-box-label">The Marketing Illusion</div>
                  <div className="case-price-item">
                    <span className="item-k">Claimed MRP:</span>
                    <span className="item-v strikethrough">₹1,499</span>
                  </div>
                  <div className="case-price-item">
                    <span className="item-k">Selling Price:</span>
                    <span className="item-v font-bold">₹699</span>
                  </div>
                  <div className="case-price-item">
                    <span className="item-k">Advertised Discount:</span>
                    <span className="item-v discount-fake">53% OFF!</span>
                  </div>
                  <div className="case-verdict verdict-suspicious-box">
                    <span>⚠️ Suspicious (Fake MRP)</span>
                  </div>
                </div>

                <div className="case-box reality-box">
                  <div className="case-box-label">Fairlytics Reality Check</div>
                  <div className="case-price-item">
                    <span className="item-k">Market MRP:</span>
                    <span className="item-v">~₹799</span>
                  </div>
                  <div className="case-price-item">
                    <span className="item-k">MRP Multiple:</span>
                    <span className="item-v multiple-alert">2.14x (Inflated)</span>
                  </div>
                  <div className="case-price-item">
                    <span className="item-k">Real Savings:</span>
                    <span className="item-v text-muted">~₹100 (12.5%)</span>
                  </div>
                  <div className="case-verdict verdict-genuine-box">
                    <span>✓ Identified Fake MRP</span>
                  </div>
                </div>
              </div>

              <div className="case-footer-caption">
                * Illustrative transparency example demonstrating how artificial reference price inflation is algorithmically detected by Fairlytics.
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
