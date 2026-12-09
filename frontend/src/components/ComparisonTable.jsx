import React from 'react';

export default function ComparisonTable({ listings = [], bestDeal = null }) {
  if (!listings || listings.length === 0) return null;

  return (
    <div className="card">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem', flexWrap: 'wrap', gap: '0.5rem' }}>
        <h3 style={{ fontSize: '1.2rem', fontWeight: 700 }}>
          All Marketplace Listings ({listings.length} Platforms)
        </h3>
        <span style={{ fontSize: '0.85rem', color: 'var(--text-muted)' }}>
          Sorted by selling price (Lowest to Highest)
        </span>
      </div>

      <div className="table-responsive">
        <table className="data-table">
          <thead>
            <tr>
              <th>Platform</th>
              <th>Selling Price</th>
              <th>Listed MRP</th>
              <th>Discount</th>
              <th>MRP Multiple</th>
              <th>Authenticity Verdict</th>
              <th>Analysis Details</th>
            </tr>
          </thead>
          <tbody>
            {listings.map((item, idx) => {
              const isBest =
                bestDeal &&
                item.platform === bestDeal.platform &&
                item.price === bestDeal.price;
              const isGenuine = item.verdict === 'Genuine';

              return (
                <tr key={`${item.platform}-${idx}`} className={isBest ? 'highlight-best-deal' : ''}>
                  <td>
                    <span className={`platform-pill platform-${(item.platform || '').toLowerCase()}`}>
                      {item.platform}
                    </span>
                    {isBest && <span className="best-pick-tag">Best Pick</span>}
                  </td>
                  <td style={{ fontWeight: 700, fontSize: '1rem', color: 'var(--text-main)' }}>
                    ₹{item.price?.toFixed(2)}
                  </td>
                  <td style={{ color: 'var(--text-muted)' }}>
                    ₹{item.mrp?.toFixed(2)}
                  </td>
                  <td style={{ fontWeight: 600 }}>
                    {item.discount_pct?.toFixed(1)}%
                  </td>
                  <td>
                    {item.mrp_multiple ? `${item.mrp_multiple.toFixed(2)}x` : 'N/A'}
                  </td>
                  <td>
                    <span className={`badge ${isGenuine ? 'badge-genuine' : 'badge-suspicious'}`}>
                      {isGenuine ? '✓ Genuine' : '✕ Suspicious'}
                    </span>
                  </td>
                  <td className="td-reason">
                    {item.reason}
                  </td>
                </tr>
              );
            })}
          </tbody>
        </table>
      </div>
    </div>
  );
}
