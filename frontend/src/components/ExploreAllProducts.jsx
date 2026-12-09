import React, { useState, useMemo } from 'react';
import ProductCard from './ProductCard';
import ProductSkeleton from './ProductSkeleton';

const CATEGORIES = [
  'All',
  'Electronics',
  'Fashion',
  'Beauty',
  'Home & Kitchen',
  'Sports & Travel',
  'Jewellery & Watches',
  'Books & Stationery',
];

const PLATFORMS = [
  'All Platforms',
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

export default function ExploreAllProducts({
  products = [],
  loading = false,
  error = '',
  onRetry,
  onCompare,
}) {
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('All');
  const [selectedPlatform, setSelectedPlatform] = useState('All Platforms');

  const filteredProducts = useMemo(() => {
    return (products || []).filter((item) => {
      // Search matching product name or brand
      const matchSearch =
        !searchTerm.trim() ||
        item.product_name.toLowerCase().includes(searchTerm.toLowerCase()) ||
        (item.brand && item.brand.toLowerCase().includes(searchTerm.toLowerCase())) ||
        (item.category && item.category.toLowerCase().includes(searchTerm.toLowerCase()));

      // Category matching
      const matchCategory =
        selectedCategory === 'All' ||
        (item.category && item.category.toLowerCase() === selectedCategory.toLowerCase());

      // Platform matching (checks if product is available on this platform)
      const matchPlatform =
        selectedPlatform === 'All Platforms' ||
        item.platform === selectedPlatform ||
        (item.platforms && item.platforms.includes(selectedPlatform));

      return matchSearch && matchCategory && matchPlatform;
    });
  }, [products, searchTerm, selectedCategory, selectedPlatform]);

  const handleResetFilters = () => {
    setSearchTerm('');
    setSelectedCategory('All');
    setSelectedPlatform('All Platforms');
  };

  const isFiltered =
    searchTerm.trim() !== '' ||
    selectedCategory !== 'All' ||
    selectedPlatform !== 'All Platforms';

  return (
    <section id="explore-catalog-section" className="explore-products-section">
      <div className="container">
        <div className="section-header-center">
          <span className="section-pill-tag tag-explore">Complete Catalog</span>
          <h2 className="section-title-large">Explore All Products</h2>
          <p className="section-subtitle-text">
            Search, filter, and compare across verified Electronics, Fashion, Beauty, Home & Kitchen, Sports & Travel, and more.
          </p>
        </div>

        {/* Filter Controls Bar */}
        <div className="catalog-filters-bar">
          <div className="search-input-wrapper">
            <span className="search-icon-prefix">🔍</span>
            <input
              type="text"
              className="catalog-search-input"
              placeholder="Search products, brands, or categories..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
            />
            {searchTerm && (
              <button
                className="search-clear-btn"
                onClick={() => setSearchTerm('')}
                title="Clear search"
              >
                ✕
              </button>
            )}
          </div>

          <div className="platform-select-wrapper">
            <label className="filter-label-inline">Store:</label>
            <select
              className="platform-filter-select"
              value={selectedPlatform}
              onChange={(e) => setSelectedPlatform(e.target.value)}
            >
              {PLATFORMS.map((plat) => (
                <option key={plat} value={plat}>
                  {plat}
                </option>
              ))}
            </select>
          </div>
        </div>

        {/* Category Pills Bar */}
        <div className="category-pills-bar">
          {CATEGORIES.map((cat) => (
            <button
              key={cat}
              className={`category-filter-pill ${selectedCategory === cat ? 'active' : ''}`}
              onClick={() => setSelectedCategory(cat)}
            >
              {cat}
            </button>
          ))}
          {isFiltered && (
            <button className="reset-filters-btn" onClick={handleResetFilters}>
              Reset Filters
            </button>
          )}
        </div>

        {/* Results Counter */}
        {!loading && !error && (
          <div className="catalog-results-count">
            Showing <strong>{filteredProducts.length}</strong> of{' '}
            <strong>{products.length}</strong> products
            {isFiltered && <span className="filtered-hint"> (filters applied)</span>}
          </div>
        )}

        {/* Error State */}
        {error ? (
          <div className="catalog-error-state">
            <div className="error-icon-box">⚠️</div>
            <h3>Unable to load the product catalogue.</h3>
            <p>Make sure the Fairlytics backend is running and reachable.</p>
            {onRetry && (
              <button onClick={onRetry} className="btn btn-primary" style={{ marginTop: '1rem' }}>
                Retry Loading Catalog
              </button>
            )}
          </div>
        ) : loading ? (
          <div className="products-grid-layout">
            {Array(8)
              .fill(0)
              .map((_, i) => (
                <ProductSkeleton key={i} />
              ))}
          </div>
        ) : filteredProducts.length > 0 ? (
          <div className="products-grid-layout">
            {filteredProducts.map((prod) => (
              <ProductCard
                key={prod.product_name}
                product={prod}
                onCompare={onCompare}
              />
            ))}
          </div>
        ) : (
          <div className="catalog-empty-search">
            <div className="empty-search-icon">🔍</div>
            <h3>No products found</h3>
            <p>We couldn't find any products matching your search or filters.</p>
            <button onClick={handleResetFilters} className="btn btn-outline" style={{ marginTop: '1rem' }}>
              Clear All Filters
            </button>
          </div>
        )}
      </div>
    </section>
  );
}
