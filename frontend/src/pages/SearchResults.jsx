import React, { useState, useEffect, useRef } from 'react';
import { useSearchParams, useNavigate, Link } from 'react-router-dom';
import api from '../services/api';
import LoadingSpinner from '../components/LoadingSpinner';

const CATEGORIES_LIST = [
  'All',
  'Electronics',
  'Fashion',
  'Beauty',
  'Home & Kitchen',
  'Sports & Travel',
  'Jewellery & Watches',
  'Books & Stationery',
];

const PLATFORMS_LIST = [
  'All',
  'Amazon',
  'Flipkart',
  'Croma',
  'Reliance Digital',
  'Myntra',
  'Nykaa',
  'Ajio',
  'Meesho',
  'Tata CLiQ',
];

export default function SearchResults() {
  const [searchParams, setSearchParams] = useSearchParams();
  const navigate = useNavigate();

  // Query state derived from URL
  const query = searchParams.get('q') || '';
  const categoryParam = searchParams.get('category') || 'All';
  const platformParam = searchParams.get('platform') || 'All';
  const minPriceParam = searchParams.get('min_price') || '';
  const maxPriceParam = searchParams.get('max_price') || '';
  const minDiscountParam = searchParams.get('min_discount') || '';
  const verdictParam = searchParams.get('verdict') || 'All';
  const sortParam = searchParams.get('sort') || 'relevance';
  const pageParam = parseInt(searchParams.get('page') || '1', 10);

  // Search input and autocomplete state
  const [searchInput, setSearchInput] = useState(query);
  const [suggestions, setSuggestions] = useState([]);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const debounceRef = useRef(null);
  const searchBoxRef = useRef(null);

  // Results state
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [products, setProducts] = useState([]);
  const [total, setTotal] = useState(0);
  const [totalPages, setTotalPages] = useState(1);
  const [sourceLabel, setSourceLabel] = useState('Demo marketplace data');

  // Sync search input when URL query changes
  useEffect(() => {
    setSearchInput(query);
  }, [query]);

  // Click outside to dismiss autocomplete
  useEffect(() => {
    function handleClickOutside(e) {
      if (searchBoxRef.current && !searchBoxRef.current.contains(e.target)) {
        setShowSuggestions(false);
      }
    }
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  // Fetch search results on URL param change
  useEffect(() => {
    async function fetchResults() {
      try {
        setLoading(true);
        setError('');
        const res = await api.searchProducts({
          q: query,
          category: categoryParam !== 'All' ? categoryParam : '',
          platform: platformParam !== 'All' ? platformParam : '',
          min_price: minPriceParam,
          max_price: maxPriceParam,
          min_discount: minDiscountParam,
          verdict: verdictParam !== 'All' ? verdictParam.toLowerCase() : '',
          sort: sortParam,
          page: pageParam,
          limit: 12,
        });

        setProducts(res.products || []);
        setTotal(res.total || 0);
        setTotalPages(res.total_pages || 1);
        if (res.source_label) {
          setSourceLabel(res.source_label);
        }
      } catch (err) {
        setError(err.message || 'Failed to search marketplace products.');
      } finally {
        setLoading(false);
      }
    }

    fetchResults();
  }, [
    query,
    categoryParam,
    platformParam,
    minPriceParam,
    maxPriceParam,
    minDiscountParam,
    verdictParam,
    sortParam,
    pageParam,
  ]);

  // Autocomplete debouncing (250ms)
  const handleInputChange = (e) => {
    const val = e.target.value;
    setSearchInput(val);

    if (debounceRef.current) clearTimeout(debounceRef.current);

    if (val.trim().length >= 2) {
      debounceRef.current = setTimeout(async () => {
        try {
          const res = await api.getSearchSuggestions(val.trim(), 6);
          setSuggestions(res.suggestions || []);
          setShowSuggestions(true);
        } catch {
          setSuggestions([]);
        }
      }, 250);
    } else {
      setSuggestions([]);
      setShowSuggestions(false);
    }
  };

  const handleSearchSubmit = (e) => {
    if (e) e.preventDefault();
    setShowSuggestions(false);
    updateParam('q', searchInput.trim(), true);
  };

  const handleSuggestionClick = (suggestedText) => {
    setSearchInput(suggestedText);
    setShowSuggestions(false);
    updateParam('q', suggestedText, true);
  };

  const updateParam = (key, value, resetPage = true) => {
    const nextParams = new URLSearchParams(searchParams);
    if (value && value !== 'All') {
      nextParams.set(key, value);
    } else {
      nextParams.delete(key);
    }
    if (resetPage) {
      nextParams.set('page', '1');
    }
    setSearchParams(nextParams);
  };

  const handleResetFilters = () => {
    setSearchParams({ q: query, page: '1' });
  };

  const handleQuickPrice = (min, max) => {
    const nextParams = new URLSearchParams(searchParams);
    if (min) nextParams.set('min_price', min);
    else nextParams.delete('min_price');

    if (max) nextParams.set('max_price', max);
    else nextParams.delete('max_price');

    nextParams.set('page', '1');
    setSearchParams(nextParams);
  };

  const activeFiltersCount = [
    categoryParam !== 'All',
    platformParam !== 'All',
    !!minPriceParam,
    !!maxPriceParam,
    !!minDiscountParam,
    verdictParam !== 'All',
  ].filter(Boolean).length;

  return (
    <div className="search-results-page">
      {/* Top Search Bar Header */}
      <section className="search-header-hero">
        <div className="container">
          <div className="search-bar-wrapper" ref={searchBoxRef}>
            <form onSubmit={handleSearchSubmit} className="search-form-hero">
              <span className="search-icon-left">🔍</span>
              <input
                type="text"
                className="search-input-hero"
                placeholder="Search products, brands or categories..."
                value={searchInput}
                onChange={handleInputChange}
                onFocus={() => {
                  if (suggestions.length > 0) setShowSuggestions(true);
                }}
              />
              {searchInput && (
                <button
                  type="button"
                  className="search-clear-btn"
                  onClick={() => {
                    setSearchInput('');
                    updateParam('q', '', true);
                  }}
                  title="Clear search"
                >
                  ✕
                </button>
              )}
              <button type="submit" className="search-submit-hero-btn">
                Search
              </button>
            </form>

            {/* Autocomplete Suggestions Dropdown */}
            {showSuggestions && suggestions.length > 0 && (
              <div className="search-suggestions-dropdown">
                <div className="suggestions-header">Quick Suggestions</div>
                {suggestions.map((item, idx) => (
                  <div
                    key={idx}
                    className="suggestion-item"
                    onClick={() => handleSuggestionClick(item)}
                  >
                    <span className="suggestion-icon">⚡</span>
                    <span className="suggestion-text">{item}</span>
                  </div>
                ))}
              </div>
            )}
          </div>

          {/* Quick Search Tag Pills */}
          <div className="quick-tags-container">
            <span className="quick-tags-label">Popular searches:</span>
            {['Lipstick', 'Sunscreen', 'Serum', 'Sneakers', 'Maybelline'].map((tag) => (
              <button
                key={tag}
                type="button"
                className="quick-tag-pill"
                onClick={() => {
                  setSearchInput(tag);
                  updateParam('q', tag, true);
                }}
              >
                {tag}
              </button>
            ))}
          </div>
        </div>
      </section>

      {/* Main Results Layout */}
      <div className="container search-layout-container">
        {/* Results Title & Sort Controls */}
        <div className="search-results-topbar">
          <div className="search-heading-meta">
            <h1 className="search-page-title">
              {query ? (
                <>
                  Search results for <span className="query-highlight">"{query}"</span>
                </>
              ) : (
                'All Marketplace Products'
              )}
            </h1>
            <div className="search-meta-badges">
              <span className="results-count-badge">
                {loading ? 'Searching...' : `${total} products found`}
              </span>
              <span className="provider-mode-badge" title="Data source status">
                🛡️ {sourceLabel}
              </span>
            </div>
          </div>

          {/* Sort Dropdown */}
          <div className="search-sort-group">
            <label htmlFor="search-sort-select" className="sort-label">
              Sort by:
            </label>
            <select
              id="search-sort-select"
              className="sort-dropdown-select"
              value={sortParam}
              onChange={(e) => updateParam('sort', e.target.value, false)}
            >
              <option value="relevance">Relevance</option>
              <option value="price_asc">Price: Low to High</option>
              <option value="price_desc">Price: High to Low</option>
              <option value="discount_desc">Discount: High to Low</option>
              <option value="best_genuine">Best Genuine Deal</option>
            </select>
          </div>
        </div>

        {/* Active Filter Pills Bar */}
        {activeFiltersCount > 0 && (
          <div className="active-filters-chips-bar">
            <span className="chips-label">Active filters:</span>
            {categoryParam !== 'All' && (
              <span className="filter-chip">
                Category: {categoryParam}
                <button onClick={() => updateParam('category', 'All')}>✕</button>
              </span>
            )}
            {platformParam !== 'All' && (
              <span className="filter-chip">
                Platform: {platformParam}
                <button onClick={() => updateParam('platform', 'All')}>✕</button>
              </span>
            )}
            {(minPriceParam || maxPriceParam) && (
              <span className="filter-chip">
                Price: ₹{minPriceParam || '0'} - ₹{maxPriceParam || 'Max'}
                <button
                  onClick={() => {
                    const np = new URLSearchParams(searchParams);
                    np.delete('min_price');
                    np.delete('max_price');
                    setSearchParams(np);
                  }}
                >
                  ✕
                </button>
              </span>
            )}
            {minDiscountParam && (
              <span className="filter-chip">
                Min {minDiscountParam}% OFF
                <button onClick={() => updateParam('min_discount', '')}>✕</button>
              </span>
            )}
            {verdictParam !== 'All' && (
              <span className="filter-chip">
                Verdict: {verdictParam}
                <button onClick={() => updateParam('verdict', 'All')}>✕</button>
              </span>
            )}
            <button className="clear-all-filters-btn" onClick={handleResetFilters}>
              Reset all filters
            </button>
          </div>
        )}

        <div className="search-grid-layout">
          {/* Left Filters Sidebar */}
          <aside className="search-filters-sidebar">
            <div className="filter-box">
              <div className="filter-box-header">
                <h3>Filters</h3>
                {activeFiltersCount > 0 && (
                  <button className="sidebar-reset-link" onClick={handleResetFilters}>
                    Clear
                  </button>
                )}
              </div>

              {/* 1. Category Filter */}
              <div className="filter-group">
                <h4 className="filter-group-title">Category</h4>
                <div className="filter-pill-list">
                  {CATEGORIES_LIST.map((cat) => (
                    <button
                      key={cat}
                      type="button"
                      className={`filter-pill-btn ${categoryParam === cat ? 'active' : ''}`}
                      onClick={() => updateParam('category', cat)}
                    >
                      {cat}
                    </button>
                  ))}
                </div>
              </div>

              {/* 2. Platform Filter */}
              <div className="filter-group">
                <h4 className="filter-group-title">Platform</h4>
                <div className="filter-pill-list">
                  {PLATFORMS_LIST.map((plat) => (
                    <button
                      key={plat}
                      type="button"
                      className={`filter-pill-btn ${platformParam === plat ? 'active' : ''}`}
                      onClick={() => updateParam('platform', plat)}
                    >
                      {plat}
                    </button>
                  ))}
                </div>
              </div>

              {/* 3. Fairlytics Verdict Filter */}
              <div className="filter-group">
                <h4 className="filter-group-title">Fairlytics Verdict</h4>
                <div className="verdict-filter-options">
                  <label className="verdict-radio-label">
                    <input
                      type="radio"
                      name="verdict_filter"
                      checked={verdictParam === 'All'}
                      onChange={() => updateParam('verdict', 'All')}
                    />
                    <span>All Listings</span>
                  </label>
                  <label className="verdict-radio-label text-genuine">
                    <input
                      type="radio"
                      name="verdict_filter"
                      checked={verdictParam === 'Genuine'}
                      onChange={() => updateParam('verdict', 'Genuine')}
                    />
                    <span>✓ Genuine Deals Only</span>
                  </label>
                  <label className="verdict-radio-label text-suspicious">
                    <input
                      type="radio"
                      name="verdict_filter"
                      checked={verdictParam === 'Suspicious'}
                      onChange={() => updateParam('verdict', 'Suspicious')}
                    />
                    <span>⚠️ Suspicious / Inflated</span>
                  </label>
                </div>
              </div>

              {/* 4. Price Range */}
              <div className="filter-group">
                <h4 className="filter-group-title">Price Range</h4>
                <div className="price-inputs-row">
                  <input
                    type="number"
                    placeholder="Min ₹"
                    className="price-mini-input"
                    value={minPriceParam}
                    onChange={(e) => updateParam('min_price', e.target.value)}
                  />
                  <span className="price-separator">—</span>
                  <input
                    type="number"
                    placeholder="Max ₹"
                    className="price-mini-input"
                    value={maxPriceParam}
                    onChange={(e) => updateParam('max_price', e.target.value)}
                  />
                </div>
                <div className="quick-price-chips">
                  <button onClick={() => handleQuickPrice('', '500')}>Under ₹500</button>
                  <button onClick={() => handleQuickPrice('500', '1000')}>₹500 - ₹1000</button>
                  <button onClick={() => handleQuickPrice('1000', '2500')}>₹1000 - ₹2500</button>
                  <button onClick={() => handleQuickPrice('2500', '')}>₹2500+</button>
                </div>
              </div>

              {/* 5. Minimum Discount */}
              <div className="filter-group">
                <h4 className="filter-group-title">Minimum Discount</h4>
                <div className="discount-pills">
                  {['', '10', '25', '40'].map((d) => (
                    <button
                      key={d}
                      className={`filter-pill-btn ${minDiscountParam === d ? 'active' : ''}`}
                      onClick={() => updateParam('min_discount', d)}
                    >
                      {d ? `${d}%+ OFF` : 'Any'}
                    </button>
                  ))}
                </div>
              </div>
            </div>
          </aside>

          {/* Right Product Grid */}
          <main className="search-results-main">
            {error && (
              <div className="alert alert-error" style={{ marginBottom: '1.5rem' }}>
                <span>⚠️</span>
                <span>{error}</span>
              </div>
            )}

            {loading ? (
              <div className="search-loading-state">
                <LoadingSpinner message="Scanning 16+ marketplaces & evaluating authenticity..." />
                <div className="products-grid-skeleton">
                  {[...Array(6)].map((_, i) => (
                    <div key={i} className="product-skeleton-card">
                      <div className="skeleton-image pulse" />
                      <div className="skeleton-title pulse" />
                      <div className="skeleton-meta pulse" />
                      <div className="skeleton-price pulse" />
                    </div>
                  ))}
                </div>
              </div>
            ) : products.length === 0 ? (
              /* Empty State */
              <div className="empty-search-state">
                <div className="empty-search-icon">🔍</div>
                <h3 className="empty-search-title">No products found</h3>
                <p className="empty-search-text">
                  We couldn't find matches for {query ? `"${query}"` : 'the selected criteria'}. Try a
                  different product, brand or category.
                </p>
                <div className="empty-actions">
                  <button className="btn btn-primary" onClick={handleResetFilters}>
                    Reset All Filters
                  </button>
                  <Link to="/" className="btn btn-outline">
                    Back to Home
                  </Link>
                </div>
              </div>
            ) : (
              /* Product Grid */
              <>
                <div className="products-result-grid">
                  {products.map((item) => (
                    <SearchResultCard key={item.id} product={item} />
                  ))}
                </div>

                {/* Pagination */}
                {totalPages > 1 && (
                  <div className="search-pagination-bar">
                    <button
                      className="pagination-nav-btn"
                      disabled={pageParam <= 1}
                      onClick={() => updateParam('page', (pageParam - 1).toString(), false)}
                    >
                      &larr; Previous
                    </button>

                    <div className="pagination-numbers">
                      {Array.from({ length: totalPages }, (_, i) => i + 1)
                        .filter((p) => p === 1 || p === totalPages || Math.abs(p - pageParam) <= 2)
                        .map((p, idx, arr) => (
                          <React.Fragment key={p}>
                            {idx > 0 && arr[idx - 1] !== p - 1 && (
                              <span className="pagination-ellipsis">...</span>
                            )}
                            <button
                              className={`pagination-num-btn ${pageParam === p ? 'active' : ''}`}
                              onClick={() => updateParam('page', p.toString(), false)}
                            >
                              {p}
                            </button>
                          </React.Fragment>
                        ))}
                    </div>

                    <button
                      className="pagination-nav-btn"
                      disabled={pageParam >= totalPages}
                      onClick={() => updateParam('page', (pageParam + 1).toString(), false)}
                    >
                      Next &rarr;
                    </button>
                  </div>
                )}
              </>
            )}
          </main>
        </div>
      </div>
    </div>
  );
}

/**
 * Polished Search Result Card Component
 */
function SearchResultCard({ product }) {
  const navigate = useNavigate();

  const lowestPrice = product.lowest_price || product.price || 0;
  const mrp = product.mrp || 0;
  const discountPct = product.discount_pct || 0;
  const isGenuine = product.has_genuine_deal;
  const bestDeal = product.best_deal || {};
  const bestPlatform = bestDeal.platform || product.best_platform || 'Marketplace';

  const imgName = product.local_image || product.image || (product.image_url ? product.image_url.replace('/products/', '') : '');
  const imageSrc = imgName ? `/products/${imgName}` : '/products/sony-wh-ch520.jpg';

  return (
    <div className="search-product-card">
      <div className="card-image-box" onClick={() => navigate(`/product/${product.id}`)}>
        <img
          src={imageSrc}
          alt={product.product_name}
          className="search-card-img"
          loading="lazy"
          onError={(e) => {
            e.currentTarget.onerror = null;
            e.currentTarget.src = '/products/sony-wh-ch520.jpg';
          }}
        />
        <div className="card-category-badge">{product.category}</div>
      </div>

      <div className="card-info-box">
        <div className="card-brand-row">
          <span className="card-brand">{product.brand || 'Fairlytics Choice'}</span>
          <span className="card-rating">★ {product.rating ? product.rating.toFixed(1) : '4.5'}</span>
        </div>

        <h3
          className="card-product-title"
          title={product.product_name}
          onClick={() => navigate(`/product/${product.id}`)}
        >
          {product.product_name}
        </h3>

        {/* Pricing & Discount */}
        <div className="card-pricing-block">
          <div className="pricing-main-row">
            <span className="card-from-label">From</span>
            <span className="card-current-price">₹{lowestPrice.toLocaleString('en-IN')}</span>
            {mrp > lowestPrice && (
              <span className="card-mrp-price">₹{mrp.toLocaleString('en-IN')}</span>
            )}
            {discountPct > 0 && (
              <span className="card-discount-badge">{Math.round(discountPct)}% OFF</span>
            )}
          </div>

          {/* Fairlytics Verdict Pill */}
          <div className="card-verdict-pill-row">
            {isGenuine ? (
              <span className="verdict-pill-genuine" title="Fairlytics verified reasonable discount">
                ✓ Fairlytics Genuine
              </span>
            ) : (
              <span
                className="verdict-pill-suspicious"
                title="Potential inflated reference price detected"
              >
                ⚠️ Suspicious / Unverified
              </span>
            )}
            <span className="best-platform-tag">Best: {bestPlatform}</span>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="card-actions-row">
          <button
            className="btn btn-primary btn-card-view"
            onClick={() => navigate(`/product/${product.id}`)}
          >
            View Product
          </button>
          <Link
            to={`/compare?product=${encodeURIComponent(product.product_name)}`}
            className="btn btn-outline btn-card-compare"
          >
            Compare Prices
          </Link>
        </div>
      </div>
    </div>
  );
}
