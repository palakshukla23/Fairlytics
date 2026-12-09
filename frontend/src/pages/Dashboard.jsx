import React, { useState, useEffect } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import api from '../services/api';
import StatCard from '../components/StatCard';
import LoadingSpinner from '../components/LoadingSpinner';

export default function Dashboard() {
  const [dashboardData, setDashboardData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const navigate = useNavigate();

  useEffect(() => {
    async function fetchDashboard() {
      try {
        setLoading(true);
        const data = await api.getDashboard();
        setDashboardData(data);
      } catch (err) {
        setError(err.message || 'Failed to load dashboard metrics.');
      } finally {
        setLoading(false);
      }
    }

    fetchDashboard();
  }, []);

  if (loading) {
    return (
      <div className="container" style={{ padding: '3rem 1.5rem' }}>
        <LoadingSpinner message="Calculating market metrics and aggregate pricing authenticity..." />
      </div>
    );
  }

  const stats = dashboardData?.stats || {
    total_products: 127,
    total_listings: 591,
    genuine_count: 473,
    suspicious_count: 118,
  };
  const summaries = dashboardData?.product_summaries || [];
  const recentSearches = dashboardData?.recent_searches || [];
  const recentComparisons = dashboardData?.recent_comparisons || [];

  const totalListings = stats.total_listings || 1;
  const genuinePct = ((stats.genuine_count / totalListings) * 100).toFixed(1);
  const suspiciousPct = ((stats.suspicious_count / totalListings) * 100).toFixed(1);

  return (
    <div className="container dashboard-container" style={{ padding: '2.5rem 1.5rem' }}>
      <div className="dashboard-header-block" style={{ marginBottom: '2rem' }}>
        <div className="hero-pill-badge" style={{ marginBottom: '0.75rem' }}>
          <span>📊 Intelligence Dashboard</span>
        </div>
        <h1 style={{ fontSize: '2.2rem', fontWeight: 800, color: 'var(--text-main)', letterSpacing: '-0.03em' }}>
          Marketplace Pricing Intelligence
        </h1>
        <p style={{ color: 'var(--text-muted)', fontSize: '1.05rem', marginTop: '0.25rem' }}>
          Aggregate price authenticity breakdown across 16+ shopping platforms.
        </p>
      </div>

      {error && (
        <div className="alert alert-error" style={{ marginBottom: '1.5rem' }}>
          <span>⚠️</span>
          <span>{error}</span>
        </div>
      )}

      {/* 4 Stat Cards */}
      <div className="stats-grid" style={{ gridTemplateColumns: 'repeat(auto-fit, minmax(240px, 1fr))', marginBottom: '2rem' }}>
        <StatCard
          label="Total Products in Catalogue"
          value={stats.total_products || 127}
          subtext="Beauty, Skincare, Makeup & Lifestyle"
          icon="🏷️"
          type="total"
        />
        <StatCard
          label="Tracked Platform Listings"
          value={stats.total_listings || 591}
          subtext="Simulated multi-platform marketplace offers"
          icon="📦"
          type="total"
        />
        <StatCard
          label="Verified Genuine Deals"
          value={stats.genuine_count || 473}
          subtext={`${genuinePct}% authentic market discounts`}
          icon="✓"
          type="genuine"
        />
        <StatCard
          label="Suspicious / Inflated MRPs"
          value={stats.suspicious_count || 118}
          subtext={`${suspiciousPct}% artificial price markups caught`}
          icon="⚠️"
          type="suspicious"
        />
      </div>

      {/* History Row: Recent Searches & Recent Comparisons */}
      {(recentSearches.length > 0 || recentComparisons.length > 0) && (
        <div className="dashboard-history-row" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))', gap: '1.5rem', marginBottom: '2.5rem' }}>
          {/* Recent Searches */}
          <div className="card history-box">
            <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <span>🔍</span>
              <span>Your Recent Searches</span>
            </h3>
            {recentSearches.length > 0 ? (
              <div style={{ display: 'flex', flexWrap: 'wrap', gap: '0.5rem' }}>
                {recentSearches.map((term, i) => (
                  <button
                    key={i}
                    className="quick-tag-pill"
                    style={{ fontSize: '0.85rem' }}
                    onClick={() => navigate(`/search?q=${encodeURIComponent(term)}`)}
                  >
                    {term} &rarr;
                  </button>
                ))}
              </div>
            ) : (
              <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>No recent searches recorded yet.</p>
            )}
          </div>

          {/* Recent Comparisons */}
          <div className="card history-box">
            <h3 style={{ fontSize: '1.15rem', fontWeight: 700, marginBottom: '1rem', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
              <span>⚖️</span>
              <span>Recently Compared Products</span>
            </h3>
            {recentComparisons.length > 0 ? (
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem' }}>
                {recentComparisons.map((item, i) => (
                  <div
                    key={i}
                    style={{
                      display: 'flex',
                      justifyContent: 'space-between',
                      alignItems: 'center',
                      padding: '0.5rem 0.75rem',
                      background: 'rgba(255,255,255,0.03)',
                      borderRadius: '8px',
                    }}
                  >
                    <span style={{ fontSize: '0.9rem', fontWeight: 600, color: 'var(--text-main)', maxWidth: '240px', overflow: 'hidden', textOverflow: 'ellipsis', whiteSpace: 'nowrap' }}>
                      {item.product_name}
                    </span>
                    <Link
                      to={`/compare?product=${encodeURIComponent(item.product_name)}`}
                      className="btn btn-sm btn-outline"
                      style={{ fontSize: '0.8rem', padding: '0.25rem 0.6rem' }}
                    >
                      Compare &rarr;
                    </Link>
                  </div>
                ))}
              </div>
            ) : (
              <p style={{ color: 'var(--text-muted)', fontSize: '0.9rem' }}>No products compared recently.</p>
            )}
          </div>
        </div>
      )}

      {/* Product Deal Summaries Table */}
      <div className="card">
        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.25rem', flexWrap: 'wrap', gap: '0.5rem' }}>
          <div>
            <h3 style={{ fontSize: '1.25rem', fontWeight: 700 }}>Best Verified Deals by Product</h3>
            <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)', marginTop: '0.2rem' }}>
              Showing verified best genuine deals vs warning items with inflated reference prices.
            </p>
          </div>
          <Link to="/search" className="btn btn-sm btn-primary">
            Explore All {stats.total_products || 127} Products &rarr;
          </Link>
        </div>

        <div className="table-responsive">
          <table className="data-table">
            <thead>
              <tr>
                <th>Product Name</th>
                <th>Category</th>
                <th>Platforms</th>
                <th>Lowest Price</th>
                <th>Best Platform</th>
                <th>Deal Authenticity</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {summaries.map((item, idx) => {
                const isGenuine = item.is_best_genuine;
                return (
                  <tr key={`${item.product_name}-${idx}`}>
                    <td style={{ fontWeight: 700, color: 'var(--text-main)' }}>
                      {item.product_name}
                    </td>
                    <td>
                      <span className="deal-category-pill" style={{ marginBottom: 0 }}>
                        {item.category}
                      </span>
                    </td>
                    <td>{item.listings_count} platforms</td>
                    <td style={{ fontWeight: 700, fontSize: '1rem', color: 'var(--text-main)' }}>
                      {item.best_price ? `₹${item.best_price.toFixed(2)}` : 'N/A'}
                    </td>
                    <td>
                      {item.best_platform ? (
                        <span className={`platform-pill platform-${item.best_platform.toLowerCase()}`}>
                          {item.best_platform}
                        </span>
                      ) : (
                        'N/A'
                      )}
                    </td>
                    <td>
                      <span className={`badge ${isGenuine ? 'badge-genuine' : 'badge-suspicious'}`}>
                        {isGenuine ? '✓ Genuine Deal' : '⚠️ Unverified / Inflated'}
                      </span>
                    </td>
                    <td>
                      <Link
                        to={`/compare?product=${encodeURIComponent(item.product_name)}`}
                        className="btn btn-sm btn-outline"
                      >
                        Analyze &rarr;
                      </Link>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
}
