import React, { useState, useRef, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../services/api';

export default function Hero({ onCompareClick, onExploreClick }) {
  const navigate = useNavigate();
  const [searchTerm, setSearchTerm] = useState('');
  const [suggestions, setSuggestions] = useState([]);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const debounceTimer = useRef(null);
  const searchBoxRef = useRef(null);

  // Close suggestions when clicking outside
  useEffect(() => {
    function handleClickOutside(e) {
      if (searchBoxRef.current && !searchBoxRef.current.contains(e.target)) {
        setShowSuggestions(false);
      }
    }
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  const handleInputChange = (e) => {
    const val = e.target.value;
    setSearchTerm(val);

    if (debounceTimer.current) clearTimeout(debounceTimer.current);

    if (val.trim().length >= 2) {
      debounceTimer.current = setTimeout(async () => {
        try {
          const res = await api.getSearchSuggestions(val.trim(), 6);
          setSuggestions(res.suggestions || []);
          setShowSuggestions(true);
        } catch {
          setSuggestions([]);
        }
      }, 300);
    } else {
      setSuggestions([]);
      setShowSuggestions(false);
    }
  };

  const handleSearchSubmit = (e) => {
    if (e) e.preventDefault();
    setShowSuggestions(false);
    const q = searchTerm.trim();
    if (q) {
      navigate(`/search?q=${encodeURIComponent(q)}`);
    } else {
      navigate('/search');
    }
  };

  const handleSuggestionSelect = (item) => {
    setSearchTerm(item);
    setShowSuggestions(false);
    navigate(`/search?q=${encodeURIComponent(item)}`);
  };

  return (
    <section className="hero-master">
      <div className="container hero-container">
        <div className="hero-content">
          <div className="hero-pill-badge">
            <span className="hero-pill-sparkle">✨</span>
            <span>AI-Based Pricing Intelligence</span>
          </div>

          <h1 className="hero-main-heading">
            Compare Before <span className="text-gradient">You Buy.</span>
          </h1>

          <p className="hero-subheading">
            Find the real deal. Detect fake discounts. Shop smarter.
          </p>

          <p className="hero-description">
            Fairlytics compares product prices across multiple shopping platforms and helps you understand whether a discount is genuinely saving you money or masking an inflated reference price.
          </p>

          {/* Prominent Shopping Search Bar */}
          <div className="hero-search-area" ref={searchBoxRef}>
            <div className="hero-search-label">What are you looking for?</div>
            <form onSubmit={handleSearchSubmit} className="hero-search-box">
              <span className="hero-search-icon">🔍</span>
              <input
                type="text"
                className="hero-search-input"
                placeholder="Search products, brands or categories..."
                value={searchTerm}
                onChange={handleInputChange}
                onFocus={() => {
                  if (suggestions.length > 0) setShowSuggestions(true);
                }}
              />
              <button type="submit" className="btn btn-primary hero-search-btn">
                Search
              </button>
            </form>

            {/* Autocomplete Suggestions */}
            {showSuggestions && suggestions.length > 0 && (
              <div className="hero-suggestions-dropdown">
                {suggestions.map((item, idx) => (
                  <div
                    key={idx}
                    className="hero-suggestion-item"
                    onClick={() => handleSuggestionSelect(item)}
                  >
                    <span className="suggestion-bullet">⚡</span>
                    <span className="suggestion-name">{item}</span>
                  </div>
                ))}
              </div>
            )}

            {/* Quick Suggestions / Try tags */}
            <div className="hero-try-tags">
              <span className="try-label">Try:</span>
              {['Sony headphones', 'iPhone', 'Nike shoes', 'Air Fryer', 'Kurta', 'Laptop'].map((tag) => (
                <button
                  key={tag}
                  type="button"
                  className="try-tag-btn"
                  onClick={() => navigate(`/search?q=${encodeURIComponent(tag)}`)}
                >
                  {tag}
                </button>
              ))}
            </div>
          </div>

          <div className="hero-cta-group">
            <button
              onClick={onCompareClick}
              className="btn btn-outline btn-hero-secondary"
            >
              <span>Quick Product Selector &darr;</span>
            </button>
            <button
              onClick={onExploreClick}
              className="btn btn-outline btn-hero-secondary"
            >
              <span>Explore Platforms &darr;</span>
            </button>
          </div>

          <div className="hero-trust-badges">
            <div className="trust-item">
              <span className="trust-icon">✓</span>
              <span>16+ Top Stores Tracked</span>
            </div>
            <div className="trust-item">
              <span className="trust-icon">✓</span>
              <span>MRP Inflation Detection</span>
            </div>
            <div className="trust-item">
              <span className="trust-icon">✓</span>
              <span>100% Explainable Fairness</span>
            </div>
          </div>
        </div>

        <div className="hero-visual-wrapper">
          <div className="floating-preview-card">
            <div className="preview-card-header">
              <div className="preview-card-meta">
                <span className="preview-category">Electronics Intelligence</span>
                <h3 className="preview-product-name">Sony WH-CH520 Wireless Headphones</h3>
              </div>
              <div className="preview-score-pill">
                <span className="score-label">Fairness Score</span>
                <span className="score-number">96/100</span>
              </div>
            </div>

            <div className="preview-price-highlight">
              <div className="preview-price-left">
                <span className="preview-best-label">Optimal Genuine Price</span>
                <div className="preview-price-row">
                  <span className="currency-symbol">₹</span>
                  <span className="price-big">3,799</span>
                  <span className="mrp-old">₹4,990</span>
                </div>
              </div>
              <div className="preview-badge-genuine">
                ✓ Best Genuine Deal
              </div>
            </div>

            <div className="preview-listings-list">
              <div className="preview-listing-row row-best">
                <div className="listing-store">
                  <span className="store-tag amazon-tag">Amazon</span>
                  <span className="store-status">Lowest Price</span>
                </div>
                <div className="listing-pricing">
                  <span className="listing-price">₹3,799</span>
                  <span className="listing-discount">24% OFF</span>
                  <span className="mini-badge-genuine">✓ Genuine</span>
                </div>
              </div>

              <div className="preview-listing-row">
                <div className="listing-store">
                  <span className="store-tag flipkart-tag">Flipkart</span>
                </div>
                <div className="listing-pricing">
                  <span className="listing-price">₹3,899</span>
                  <span className="listing-discount">22% OFF</span>
                  <span className="mini-badge-genuine">✓ Genuine</span>
                </div>
              </div>

              <div className="preview-listing-row row-suspicious">
                <div className="listing-store">
                  <span className="store-tag nykaa-tag">Unverified Store</span>
                  <span className="store-status text-danger">MRP Inflated</span>
                </div>
                <div className="listing-pricing">
                  <span className="listing-price">₹3,700</span>
                  <span className="listing-discount text-danger">68% OFF</span>
                  <span className="mini-badge-suspicious">⚠️ Suspicious</span>
                </div>
              </div>
            </div>

            <div className="preview-card-footer">
              <span className="verdict-icon">🛡️</span>
              <span className="verdict-text">
                Fairlytics verified real discount vs artificial reference markup.
              </span>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
