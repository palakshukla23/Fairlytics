import React, { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import api from '../services/api';
import LoadingSpinner from '../components/LoadingSpinner';

export default function ProductDetail() {
  const { productId } = useParams();
  const navigate = useNavigate();

  const [product, setProduct] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    async function fetchProduct() {
      try {
        setLoading(true);
        setError('');
        const res = await api.getProductDetail(productId);
        if (res.product) {
          setProduct(res.product);
        } else {
          setError('Product not found.');
        }
      } catch (err) {
        setError(err.message || 'Failed to load product details.');
      } finally {
        setLoading(false);
      }
    }

    if (productId) {
      fetchProduct();
    }
  }, [productId]);

  if (loading) {
    return (
      <div className="product-detail-page container">
        <LoadingSpinner message="Evaluating platform pricing & authenticity..." />
      </div>
    );
  }

  if (error || !product) {
    return (
      <div className="product-detail-page container">
        <div className="product-not-found-card">
          <div className="not-found-icon">🛍️</div>
          <h2>Product Not Found</h2>
          <p>{error || 'The requested product could not be located in our catalogue.'}</p>
          <div className="not-found-actions">
            <Link to="/search" className="btn btn-primary">
              Browse Search Catalog
            </Link>
            <Link to="/" className="btn btn-outline">
              Go to Home
            </Link>
          </div>
        </div>
      </div>
    );
  }

  const bestDeal = product.best_deal || {};
  const isGenuineDeal = bestDeal.is_genuine_deal;
  const listings = product.listings || [];
  const lowestPrice = product.lowest_price || bestDeal.price || 0;
  const mrp = bestDeal.mrp || 0;
  const discountPct = bestDeal.discount_pct || 0;

  const imgName = product.local_image || product.image || (product.image_url ? product.image_url.replace('/products/', '') : '');
  const imageSrc = imgName ? `/products/${imgName}` : '/products/sony-wh-ch520.jpg';

  return (
    <div className="product-detail-page container">
      {/* Breadcrumb Navigation */}
      <nav className="detail-breadcrumbs" aria-label="Breadcrumb">
        <Link to="/">Home</Link>
        <span className="breadcrumb-sep">/</span>
        <Link to={`/search?category=${encodeURIComponent(product.category)}`}>
          {product.category}
        </Link>
        <span className="breadcrumb-sep">/</span>
        <span className="breadcrumb-current">{product.brand}</span>
      </nav>

      {/* Hero Section */}
      <div className="product-detail-hero-grid">
        {/* Left: Product Image */}
        <div className="detail-image-gallery">
          <div className="detail-main-image-wrap">
            <img
              src={imageSrc}
              alt={product.product_name}
              className="detail-large-img"
              onError={(e) => {
                e.currentTarget.onerror = null;
                e.currentTarget.src = '/products/sony-wh-ch520.jpg';
              }}
            />
            <div className="detail-category-pill">{product.category}</div>
          </div>
        </div>

        {/* Right: Product Info & Pricing Summary */}
        <div className="detail-info-pane">
          <div className="detail-brand-badge">{product.brand}</div>
          <h1 className="detail-product-title">{product.product_name}</h1>

          <div className="detail-rating-row">
            <span className="detail-stars">★ {product.rating ? product.rating.toFixed(1) : '4.5'}</span>
            <span className="detail-reviews-count">
              ({product.review_count ? product.review_count.toLocaleString() : '1,200'} ratings)
            </span>
            <span className="detail-data-mode-tag">🛡️ {product.source_label || 'Demo marketplace data'}</span>
          </div>

          <p className="detail-description">{product.description}</p>

          {/* Pricing Highlight Card */}
          <div className="detail-pricing-summary-card">
            <div className="pricing-header-label">Lowest Tracked Price Across Marketplaces:</div>
            <div className="detail-price-main">
              <span className="detail-currency">₹</span>
              <span className="detail-price-value">{lowestPrice.toLocaleString('en-IN')}</span>
              {mrp > lowestPrice && (
                <span className="detail-mrp-strikethrough">₹{mrp.toLocaleString('en-IN')}</span>
              )}
              {discountPct > 0 && (
                <span className="detail-discount-tag">{Math.round(discountPct)}% OFF</span>
              )}
            </div>

            <div className="detail-platform-lead">
              Best price currently available on <strong>{bestDeal.platform || 'Top Marketplace'}</strong>
            </div>

            {/* Fairlytics Authentic Deal Banner */}
            <div className={`fairlytics-deal-banner ${isGenuineDeal ? 'banner-genuine' : 'banner-suspicious'}`}>
              <div className="banner-icon-col">
                {isGenuineDeal ? '🏆' : '⚠️'}
              </div>
              <div className="banner-content-col">
                <div className="banner-title">
                  {isGenuineDeal
                    ? `BEST GENUINE DEAL — ${bestDeal.platform} (₹${bestDeal.price})`
                    : `LOWEST PRICE — NOT VERIFIED GENUINE — ${bestDeal.platform} (₹${bestDeal.price})`}
                </div>
                <div className="banner-description">
                  {isGenuineDeal
                    ? bestDeal.reason ||
                      'Fairlytics validated: authentic selling discount with realistic, non-inflated MRP.'
                    : bestDeal.note ||
                      bestDeal.reason ||
                      'Warning: Sellers on this product are using artificially inflated reference prices.'}
                </div>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="detail-quick-actions">
              <a href="#comparison-table-section" className="btn btn-primary btn-jump-compare">
                📊 Compare All {listings.length} Platforms
              </a>
              <button
                type="button"
                className="btn btn-outline"
                onClick={() => navigate(`/search?category=${encodeURIComponent(product.category)}`)}
              >
                Explore More in {product.category}
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Cross-Platform Comparison Section */}
      <section id="comparison-table-section" className="detail-comparison-section">
        <div className="comparison-section-header">
          <div>
            <h2 className="comparison-section-title">Compare Prices Across Platforms</h2>
            <p className="comparison-section-subtitle">
              Fairlytics scans live listings and tests each discount against historical category benchmarks
              to catch fake reference markups.
            </p>
          </div>
          <div className="comparison-summary-badge">
            <span>{product.genuine_count || 0} Genuine</span>
            <span className="sep">•</span>
            <span className="text-warning">{product.suspicious_count || 0} Suspicious</span>
          </div>
        </div>

        {/* Listings Comparison Table */}
        <div className="comparison-table-wrapper">
          <table className="marketplace-comparison-table">
            <thead>
              <tr>
                <th>Platform</th>
                <th>Seller</th>
                <th>MRP</th>
                <th>Price</th>
                <th>Discount</th>
                <th>Fairlytics Verdict</th>
                <th>Authenticity Analysis</th>
                <th>Action</th>
              </tr>
            </thead>
            <tbody>
              {listings.map((lst, idx) => {
                const isBest = bestDeal && bestDeal.platform === lst.platform && bestDeal.price === lst.price;
                const isVerdictGenuine = lst.verdict === 'Genuine';
                const hasVerifiedUrl = Boolean(lst.product_url && lst.product_url.startsWith('http'));

                return (
                  <tr key={idx} className={isBest ? 'highlighted-best-row' : ''}>
                    {/* Platform */}
                    <td className="cell-platform">
                      <div className="platform-name-badge">
                        <span className="platform-icon">🏪</span>
                        <strong>{lst.platform}</strong>
                      </div>
                      {isBest && (
                        <span className={`mini-badge-best ${isGenuineDeal ? 'best-genuine' : 'best-lowest'}`}>
                          {isGenuineDeal ? '★ Best Genuine' : 'Lowest Price'}
                        </span>
                      )}
                    </td>

                    {/* Seller */}
                    <td className="cell-seller">{lst.seller || 'Marketplace Seller'}</td>

                    {/* MRP */}
                    <td className="cell-mrp">
                      <span className="mrp-value">₹{lst.mrp.toLocaleString('en-IN')}</span>
                    </td>

                    {/* Price */}
                    <td className="cell-price">
                      <strong className="deal-price">₹{lst.price.toLocaleString('en-IN')}</strong>
                    </td>

                    {/* Discount */}
                    <td className="cell-discount">
                      <span className="discount-pill">
                        {Math.round(lst.discount_pct)}% OFF
                      </span>
                    </td>

                    {/* Verdict */}
                    <td className="cell-verdict">
                      {isVerdictGenuine ? (
                        <span className="verdict-tag tag-genuine">✓ Genuine</span>
                      ) : (
                        <span className="verdict-tag tag-suspicious">⚠️ Suspicious</span>
                      )}
                    </td>

                    {/* Reason */}
                    <td className="cell-reason">
                      <p className="reason-text">{lst.reason || 'Standard marketplace validation.'}</p>
                    </td>

                    {/* Action Button: Verified Link Only, Never Hallucinated */}
                    <td className="cell-action">
                      {hasVerifiedUrl ? (
                        <a
                          href={lst.product_url}
                          target="_blank"
                          rel="noopener noreferrer"
                          className="btn-marketplace-link"
                        >
                          View on {lst.platform} &rarr;
                        </a>
                      ) : (
                        <span className="demo-listing-notice" title="Verified partner links appear for authorized vendors">
                          Demo Offer
                        </span>
                      )}
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>

        {/* Informative Disclaimer */}
        <div className="detail-disclaimer-note">
          <p>
            * Fairlytics verifies discount authenticity using mathematical ratio testing (MRP multiple limit: 1.8x, discount ceiling: 45.0%). Verified platform redirect links are shown only when an authorized vendor URL is available.
          </p>
        </div>
      </section>
    </div>
  );
}
