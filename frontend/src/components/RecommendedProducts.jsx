import React from 'react';
import ProductCard from './ProductCard';
import ProductSkeleton from './ProductSkeleton';

export default function RecommendedProducts({
  products = [],
  loading = false,
  onCompare,
}) {
  // Deterministic diverse picks across 8 distinct categories / iconic product types
  const CANONICAL_TARGETS = [
    'Sony WH-CH520',
    'Apple iPhone 15',
    'Nike Air Max',
    'HP Pavilion 15',
    'Philips Digital Air Fryer',
    'Maybelline New York Super Stay',
    'American Tourister Ivy',
    'Anouk Women',
  ];

  let popularItems = [];
  if (products && products.length > 0) {
    // 1. First pick the 8 canonical targets if present
    for (const target of CANONICAL_TARGETS) {
      const match = products.find(
        (p) =>
          p.product_name &&
          p.product_name.toLowerCase().includes(target.toLowerCase())
      );
      if (match && !popularItems.some((x) => x.id === match.id)) {
        popularItems.push(match);
      }
    }

    // 2. If fewer than 8, supplement with 1 item per category until 8
    if (popularItems.length < 8) {
      const seenCategories = new Set(popularItems.map((p) => p.category));
      for (const p of products) {
        if (!seenCategories.has(p.category) && !popularItems.some((x) => x.id === p.id)) {
          popularItems.push(p);
          seenCategories.add(p.category);
          if (popularItems.length >= 8) break;
        }
      }
    }

    // 3. Final fallback if still under 8
    if (popularItems.length < 8) {
      for (const p of products) {
        if (!popularItems.some((x) => x.id === p.id)) {
          popularItems.push(p);
          if (popularItems.length >= 8) break;
        }
      }
    }
  }

  if (!loading && popularItems.length === 0) {
    return null;
  }

  return (
    <section className="recommended-products-section">
      <div className="container">
        <div className="section-header-center">
          <span className="section-pill-tag tag-recommend">Top Compared</span>
          <h2 className="section-title-large">Popular Products</h2>
          <p className="section-subtitle-text">
            Compare verified prices across Electronics, Smartphones, Footwear, Laptops, Kitchen Appliances, and Travel.
          </p>
        </div>

        <div className="products-grid-layout">
          {loading ? (
            Array(8)
              .fill(0)
              .map((_, i) => <ProductSkeleton key={i} />)
          ) : (
            popularItems.slice(0, 8).map((prod) => (
              <ProductCard
                key={prod.id || prod.product_name}
                product={prod}
                onCompare={onCompare}
              />
            ))
          )}
        </div>
      </div>
    </section>
  );
}
