import React from 'react';

export default function BestDealCard({ deal }) {
  if (!deal) return null;

  const isGenuine = deal.verdict === 'Genuine';
  const savings = Math.max(0, (deal.mrp || 0) - (deal.price || 0));

  return (
    <div className={`best-deal-card ${isGenuine ? 'deal-card-genuine' : 'deal-card-warning'}`}>
      <div className="best-deal-tag">
        {isGenuine ? (
          <>
            <span>🏆</span>
            <span>Recommended Genuine Best Deal</span>
          </>
        ) : (
          <>
            <span>⚠️</span>
            <span>Lowest Price Listing (No Genuine Discounts Found)</span>
          </>
        )}
      </div>

      <div className="best-deal-grid">
        <div className="deal-info-column">
          {deal.category && (
            <span className="deal-category-pill">{deal.category}</span>
          )}
          <h2 className="deal-product-title">{deal.product_name}</h2>
          <p className="deal-platform-text">
            Best available on{' '}
            <span
              className={`platform-pill platform-${(deal.platform || '').toLowerCase()}`}
              style={{ fontWeight: 700, marginLeft: '4px' }}
            >
              {deal.platform}
            </span>
          </p>

          {deal.note && (
            <div className="deal-warning-alert">
              <span>⚠️</span>
              <span>{deal.note}</span>
            </div>
          )}
        </div>

        <div className="deal-pricing-box">
          <div className="price-row">
            <span className="price-currency">₹</span>
            <span className="price-value">{deal.price?.toFixed(2)}</span>
          </div>

          <div className="mrp-savings-row">
            <span className="mrp-strikethrough">MRP: ₹{deal.mrp?.toFixed(2)}</span>
            <span className="savings-tag">
              Save ₹{savings.toFixed(2)} ({deal.discount_pct?.toFixed(1)}% OFF)
            </span>
          </div>

          <div className="verdict-status-row">
            <span className={`badge ${isGenuine ? 'badge-genuine' : 'badge-suspicious'}`}>
              {isGenuine ? '✓ Genuine Deal' : '⚠️ Suspicious Deal'}
            </span>
          </div>
        </div>
      </div>

      <div className="deal-reason-box">
        <strong>Price Intelligence Analysis:</strong> {deal.reason}
      </div>
    </div>
  );
}
