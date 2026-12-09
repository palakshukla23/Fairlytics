import React, { useState, useEffect } from 'react';
import { useSearchParams } from 'react-router-dom';
import api from '../services/api';
import Hero from '../components/Hero';
import ProductSelector from '../components/ProductSelector';
import BestDealCard from '../components/BestDealCard';
import ComparisonTable from '../components/ComparisonTable';
import FeaturedDeals from '../components/FeaturedDeals';
import RecommendedProducts from '../components/RecommendedProducts';
import ExploreAllProducts from '../components/ExploreAllProducts';
import PlatformGrid from '../components/PlatformGrid';
import FeatureCard from '../components/FeatureCard';
import HowItWorks from '../components/HowItWorks';
import TrustSection from '../components/TrustSection';
import FinalCTA from '../components/FinalCTA';
import LoadingSpinner from '../components/LoadingSpinner';

export default function Compare({ user }) {
  const [products, setProducts] = useState([]);
  const [productItems, setProductItems] = useState([]);
  const [featuredProducts, setFeaturedProducts] = useState([]);
  const [selectedProduct, setSelectedProduct] = useState('');
  const [comparisonData, setComparisonData] = useState(null);
  const [loadingProducts, setLoadingProducts] = useState(true);
  const [comparing, setComparing] = useState(false);
  const [error, setError] = useState('');

  const [searchParams, setSearchParams] = useSearchParams();

  // Load product catalog on mount
  const loadCatalog = async () => {
    try {
      setLoadingProducts(true);
      setError('');
      const data = await api.getProducts();
      const prods = data.products || [];
      const items = data.items || [];
      const featured = data.featured || [];

      setProducts(prods);
      setProductItems(items);
      setFeaturedProducts(featured);

      // Check if a product was passed in URL query param
      const queryProduct = searchParams.get('product');
      if (queryProduct && prods.includes(queryProduct)) {
        setSelectedProduct(queryProduct);
        executeComparison(queryProduct);
      } else if (prods.length > 0 && !selectedProduct) {
        setSelectedProduct(prods[0]);
      }
    } catch (err) {
      setError(err.message || 'Failed to load product catalog.');
    } finally {
      setLoadingProducts(false);
    }
  };

  useEffect(() => {
    loadCatalog();
  }, []);

  const executeComparison = async (prodName) => {
    if (!prodName) return;
    setError('');
    setComparing(true);
    try {
      const res = await api.compareProduct(prodName);
      setComparisonData(res);
      setSelectedProduct(prodName);
      setSearchParams({ product: prodName });

      // Smooth scroll up to comparison results
      const el = document.getElementById('compare-section');
      if (el) {
        el.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    } catch (err) {
      setError(err.message || 'Failed to analyze product prices.');
      setComparisonData(null);
    } finally {
      setComparing(false);
    }
  };

  const scrollToCompare = () => {
    const el = document.getElementById('compare-section');
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  };

  const scrollToPlatforms = () => {
    const el = document.getElementById('platforms-section');
    if (el) {
      el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  };

  const handlePlatformSelect = (platformName) => {
    scrollToCompare();
  };

  const handleSelectProduct = (prodName) => {
    setSelectedProduct(prodName);
  };

  const handleSubmit = (prodName) => {
    executeComparison(prodName);
  };

  return (
    <div className="home-page-flow">
      {/* 1. Hero Section */}
      <Hero
        onCompareClick={scrollToCompare}
        onExploreClick={scrollToPlatforms}
      />

      {/* 2. Product Search / Compare Section */}
      <section id="compare-section" className="compare-tool-section">
        <div className="container">
          {error && (
            <div className="alert alert-error" style={{ marginBottom: '1.5rem' }}>
              <span>⚠️</span>
              <span>{error}</span>
            </div>
          )}

          <ProductSelector
            products={products}
            selectedProduct={selectedProduct}
            onSelectProduct={handleSelectProduct}
            onSubmit={handleSubmit}
            loading={comparing}
            catalogLoading={loadingProducts}
          />

          {comparing && (
            <LoadingSpinner message="Validating discounts across Amazon, Flipkart, Nykaa, Myntra, Meesho, Purplle, Tira, and Ajio..." />
          )}

          {!comparing && comparisonData && (
            <div className="comparison-results-container">
              {/* Highlighted Best Deal Card */}
              {comparisonData.best_deal && (
                <BestDealCard deal={comparisonData.best_deal} />
              )}

              {/* Comparison Table */}
              <ComparisonTable
                listings={comparisonData.listings || []}
                bestDeal={comparisonData.best_deal}
              />
            </div>
          )}
        </div>
      </section>

      {/* 3. Featured Deals (4 Handpicked Products with Real Images) */}
      <FeaturedDeals
        featuredProducts={featuredProducts}
        loading={loadingProducts}
        onCompare={executeComparison}
      />

      {/* 4. Recommended Products (Curated Beauty Essentials) */}
      <RecommendedProducts
        products={productItems}
        loading={loadingProducts}
        onCompare={executeComparison}
      />

      {/* 5. Explore All Products (Search & Filter Complete Catalog) */}
      <ExploreAllProducts
        products={productItems}
        loading={loadingProducts}
        error={error && productItems.length === 0 ? error : ''}
        onRetry={loadCatalog}
        onCompare={executeComparison}
      />

      {/* 6. Compare Across Your Favourite Stores (16 Platforms Grid) */}
      <PlatformGrid onPlatformSelect={handlePlatformSelect} />

      {/* 7. Fairlytics Feature / Value Section ("Why Fairlytics?") */}
      <FeatureCard />

      {/* 8. How Fairlytics Works (4-Step Pipeline) */}
      <HowItWorks />

      {/* 9. Trust & Transparency Section (Deceptive Markup Graphic) */}
      <TrustSection onStartCompare={scrollToCompare} />

      {/* 10. Final Call to Action */}
      <FinalCTA onStartCompare={scrollToCompare} />

      {/* Subtle Demo Price Disclaimer */}
      <div className="demo-disclaimer-bar">
        <div className="container">
          <p>
            * Prices and discounts shown are demonstration and reference values for algorithmic validation research and may differ from live marketplace offers.
          </p>
        </div>
      </div>
    </div>
  );
}
