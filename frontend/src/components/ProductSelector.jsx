import React from 'react';

export default function ProductSelector({
  products = [],
  selectedProduct = '',
  onSelectProduct,
  onSubmit,
  loading = false,
  catalogLoading = false,
}) {
  const handleSubmit = (e) => {
    e.preventDefault();
    if (selectedProduct) {
      onSubmit(selectedProduct);
    }
  };

  const hasProducts = products && products.length > 0;

  return (
    <div className="card product-selector-card">
      <div className="selector-header">
        <h3 className="selector-title">Find the Best Deal</h3>
        <p className="selector-subtitle">
          Select a product and compare prices across marketplaces with real-time discount validation.
        </p>
      </div>

      {catalogLoading ? (
        <div className="selector-loading-state">
          <span className="spinner" style={{ width: '22px', height: '22px', borderWidth: '3px' }}></span>
          <span>Loading marketplace product catalog...</span>
        </div>
      ) : !hasProducts ? (
        <div className="selector-empty-graceful">
          <div className="empty-catalog-icon">📦</div>
          <h4>Product catalogue is being prepared</h4>
          <p>
            The live product catalog is currently syncing with the Fairlytics pricing engine. Please check back in a moment or verify the backend server.
          </p>
        </div>
      ) : (
        <form onSubmit={handleSubmit} className="product-selector-form">
          <div className="selector-form-row">
            <div className="form-group flex-1">
              <label htmlFor="product-select" className="form-label">
                Choose Product from Verified Catalog
              </label>
              <select
                id="product-select"
                className="form-control form-select"
                value={selectedProduct}
                onChange={(e) => onSelectProduct(e.target.value)}
                disabled={loading}
              >
                <option value="" disabled>
                  -- Select a product to analyze ({products.length} products available) --
                </option>
                {products.map((p) => (
                  <option key={p} value={p}>
                    {p}
                  </option>
                ))}
              </select>
            </div>
            <button
              type="submit"
              className="btn btn-primary btn-compare-submit"
              disabled={!selectedProduct || loading}
            >
              {loading ? (
                <>
                  <span className="spinner" style={{ width: '18px', height: '18px', borderWidth: '2px' }}></span>
                  <span>Validating Deals...</span>
                </>
              ) : (
                <>
                  <span>🔍 Compare Prices</span>
                </>
              )}
            </button>
          </div>
        </form>
      )}
    </div>
  );
}
