import React from 'react';
import ProductCard from './ProductCard';
import ProductSkeleton from './ProductSkeleton';

export default function FeaturedDeals({
  featuredProducts = [],
  loading = false,
  onCompare,
}) {
  return (
    <section className="featured-deals-section">
      <div className="container">
        <div className="section-header-center">
          <span className="section-pill-tag">Spotlight Deals</span>
          <h2 className="section-title-large">Featured Deals</h2>
          <p className="section-subtitle-text">
            Handpicked products worth comparing before you buy. See verified reference pricing and discount authenticity.
          </p>
        </div>

        <div className="products-grid-layout">
          {loading ? (
            Array(4)
              .fill(0)
              .map((_, i) => <ProductSkeleton key={i} />)
          ) : featuredProducts && featuredProducts.length > 0 ? (
            featuredProducts.map((prod) => (
              <ProductCard
                key={prod.product_name}
                product={prod}
                onCompare={onCompare}
                isFeatured={true}
              />
            ))
          ) : (
            <div className="empty-catalog-fallback">
              <p>No featured products available at this time.</p>
            </div>
          )}
        </div>
      </div>
    </section>
  );
}
