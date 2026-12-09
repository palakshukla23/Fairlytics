import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';

const CATEGORY_ICONS = {
  Electronics: '⚡',
  Fashion: '👔',
  Beauty: '✨',
  'Home & Kitchen': '🍳',
  'Sports & Travel': '🎒',
  'Jewellery & Watches': '💎',
  'Books & Stationery': '📚',
};

export default function ProductCard({
  product,
  onCompare,
  isFeatured = false,
}) {
  const navigate = useNavigate();
  const [imageError, setImageError] = useState(false);

  if (!product) return null;

  const {
    id,
    product_name,
    category = 'General',
    brand = '',
    local_image,
    image = '',
    image_url = '',
    rating = 4.5,
    description = '',
    best_price,
    mrp,
    discount_pct,
    platform = 'Amazon',
    verdict = 'Genuine',
    product_url,
    listings_count = 1,
  } = product;

  // Render Star Ratings
  const renderStars = (score) => {
    const fullStars = Math.floor(score);
    const hasHalf = score % 1 >= 0.3;
    return (
      <div className="product-rating-stars">
        <span className="stars-icons">
          {'★'.repeat(fullStars)}
          {hasHalf ? '★' : ''}
          {'☆'.repeat(Math.max(0, 5 - fullStars - (hasHalf ? 1 : 0)))}
        </span>
        <span className="rating-score-num">{score.toFixed(1)}</span>
      </div>
    );
  };

  // Deterministic local image mapping
  const rawImage = local_image || image || (image_url ? image_url.replace('/products/', '') : '');
  const imageSrc = rawImage ? `/products/${rawImage}` : '/products/sony-wh-ch520.jpg';

  const isGenuine = verdict === 'Genuine';
  const icon = CATEGORY_ICONS[category] || '🛍️';

  const handleCardClick = (e) => {
    // If clicked inside action buttons, let button handler manage it
    if (e.target.closest('.product-card-actions') || e.target.closest('button')) {
      return;
    }
    if (id) {
      navigate(`/product/${id}`);
    } else {
      navigate(`/search?q=${encodeURIComponent(product_name)}`);
    }
  };

  return (
    <div
      className={`product-card ${isFeatured ? 'featured-product-card' : ''}`}
      onClick={handleCardClick}
      style={{ cursor: 'pointer' }}
    >
      {isFeatured && (
        <div className="featured-ribbon-tag">
          <span>✨ Featured Deal</span>
        </div>
      )}

      <div className="product-image-container">
        {!imageError ? (
          <img
            src={imageSrc}
            alt={product_name}
            className="product-card-img"
            loading="lazy"
            onError={() => setImageError(true)}
          />
        ) : (
          <div className="product-image-fallback">
            <span className="fallback-category-icon">{icon}</span>
            <span className="fallback-text">{category}</span>
          </div>
        )}
      </div>

      <div className="product-card-body">
        <div className="product-meta-row">
          <span className="product-category-badge">{category}</span>
          {brand && <span className="product-brand-name">{brand}</span>}
        </div>

        <h4 className="product-card-title" title={product_name}>
          {product_name}
        </h4>

        {renderStars(rating)}

        <div className="product-pricing-block">
          <div className="product-platform-source">
            <span className={`platform-tag-mini platform-tag-${platform.toLowerCase().replace(/[^a-z0-9]/g, '')}`}>
              {platform}
            </span>
            <span className="listings-count-hint">
              {listings_count} store{listings_count > 1 ? 's' : ''} tracked
            </span>
          </div>

          <div className="product-price-row">
            <div className="price-main-display">
              <span className="currency-sign">₹</span>
              <span className="price-amount">{Number(best_price || 0).toLocaleString('en-IN')}</span>
            </div>
            {mrp && mrp > (best_price || 0) && (
              <div className="mrp-sub-display">
                <span className="mrp-striked">₹{Number(mrp).toLocaleString('en-IN')}</span>
                <span className={`discount-percent-badge ${isGenuine ? 'badge-discount-genuine' : 'badge-discount-suspicious'}`}>
                  {Math.round(discount_pct || 0)}% OFF
                </span>
              </div>
            )}
          </div>

          <div className="demo-price-subtext">
            * Reference price
          </div>
        </div>

        <div className="product-verdict-row">
          <span className={`verdict-pill-badge ${isGenuine ? 'verdict-pill-genuine' : 'verdict-pill-suspicious'}`}>
            {isGenuine ? '✓ Genuine Deal' : '⚠️ Suspicious Discount'}
          </span>
        </div>

        <div className="product-card-actions">
          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              if (onCompare) onCompare(product_name);
            }}
            className="btn btn-primary btn-card-compare"
          >
            <span>🔍 Compare Prices</span>
          </button>

          <button
            type="button"
            onClick={(e) => {
              e.stopPropagation();
              if (id) {
                navigate(`/product/${id}`);
              } else {
                navigate(`/search?q=${encodeURIComponent(product_name)}`);
              }
            }}
            className="btn btn-outline btn-card-view"
            title="View product details and multi-store comparison"
          >
            <span>View ↗</span>
          </button>
        </div>
      </div>
    </div>
  );
}
