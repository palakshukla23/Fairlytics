import React from 'react';

export default function ProductSkeleton() {
  return (
    <div className="product-card skeleton-card">
      <div className="skeleton-image-box skeleton-shimmer"></div>
      <div className="product-card-body">
        <div className="skeleton-line skeleton-shimmer" style={{ width: '40%', height: '14px' }}></div>
        <div className="skeleton-line skeleton-shimmer" style={{ width: '90%', height: '20px', marginTop: '8px' }}></div>
        <div className="skeleton-line skeleton-shimmer" style={{ width: '60%', height: '16px', marginTop: '6px' }}></div>
        <div className="skeleton-line skeleton-shimmer" style={{ width: '70%', height: '24px', marginTop: '16px' }}></div>
        <div className="skeleton-line skeleton-shimmer" style={{ width: '100%', height: '40px', marginTop: '18px', borderRadius: '8px' }}></div>
      </div>
    </div>
  );
}
