import React from 'react';
import PlatformCard from './PlatformCard';

const PLATFORMS_DATA = [
  {
    name: 'Amazon',
    descriptor: 'Everything you need',
    category: 'Marketplace',
    themeClass: 'theme-amazon',
    iconText: 'AZ',
  },
  {
    name: 'Flipkart',
    descriptor: 'Smart shopping',
    category: 'Marketplace',
    themeClass: 'theme-flipkart',
    iconText: 'FK',
  },
  {
    name: 'Myntra',
    descriptor: 'Fashion & beauty',
    category: 'Fashion',
    themeClass: 'theme-myntra',
    iconText: 'MY',
  },
  {
    name: 'Nykaa',
    descriptor: 'Beauty & wellness',
    category: 'Beauty',
    themeClass: 'theme-nykaa',
    iconText: 'NY',
  },
  {
    name: 'Purplle',
    descriptor: 'Beauty & cosmetics',
    category: 'Beauty',
    themeClass: 'theme-purplle',
    iconText: 'PL',
  },
  {
    name: 'Tira',
    descriptor: 'Beauty & lifestyle',
    category: 'Beauty',
    themeClass: 'theme-tira',
    iconText: 'TR',
  },
  {
    name: 'Maccaron',
    descriptor: 'Beauty & skincare',
    category: 'K-Beauty',
    themeClass: 'theme-maccaron',
    iconText: 'MC',
  },
  {
    name: 'Smytten',
    descriptor: 'Beauty discovery',
    category: 'Discovery',
    themeClass: 'theme-smytten',
    iconText: 'SM',
  },
  {
    name: 'SUGAR Cosmetics',
    descriptor: 'Makeup & beauty',
    category: 'Makeup',
    themeClass: 'theme-sugar',
    iconText: 'SG',
  },
  {
    name: 'Sephora',
    descriptor: 'Premium beauty',
    category: 'Luxury',
    themeClass: 'theme-sephora',
    iconText: 'SP',
  },
  {
    name: 'NewU',
    descriptor: 'Beauty & personal care',
    category: 'Personal Care',
    themeClass: 'theme-newu',
    iconText: 'NU',
  },
  {
    name: 'Meesho',
    descriptor: 'Affordable shopping',
    category: 'Affordable',
    themeClass: 'theme-meesho',
    iconText: 'MS',
  },
  {
    name: 'Ajio',
    descriptor: 'Fashion & lifestyle',
    category: 'Fashion',
    themeClass: 'theme-ajio',
    iconText: 'AJ',
  },
  {
    name: 'Shein',
    descriptor: 'Fashion',
    category: 'Trends',
    themeClass: 'theme-shein',
    iconText: 'SH',
  },
  {
    name: 'Zara',
    descriptor: 'Fashion',
    category: 'High Street',
    themeClass: 'theme-zara',
    iconText: 'ZR',
  },
  {
    name: 'H&M',
    descriptor: 'Fashion & lifestyle',
    category: 'Apparel',
    themeClass: 'theme-hm',
    iconText: 'HM',
  },
];

export default function PlatformGrid({ onPlatformSelect }) {
  return (
    <section id="platforms-section" className="platforms-section-wrapper">
      <div className="container">
        <div className="section-header-center">
          <span className="section-pill-tag">Marketplace Coverage</span>
          <h2 className="section-title-large">Compare Across Your Favourite Stores</h2>
          <p className="section-subtitle-text">
            Fairlytics brings prices together from the platforms you already shop on, validating real discounts in real-time.
          </p>
        </div>

        <div className="platforms-grid">
          {PLATFORMS_DATA.map((plat) => (
            <PlatformCard
              key={plat.name}
              name={plat.name}
              descriptor={plat.descriptor}
              category={plat.category}
              themeClass={plat.themeClass}
              iconText={plat.iconText}
              onClick={() => onPlatformSelect && onPlatformSelect(plat.name)}
            />
          ))}
        </div>
      </div>
    </section>
  );
}
