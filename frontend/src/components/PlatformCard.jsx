import React from 'react';

export default function PlatformCard({
  name,
  descriptor,
  category,
  themeClass,
  iconText,
  onClick,
}) {
  return (
    <div
      className={`platform-store-card ${themeClass || ''}`}
      onClick={onClick}
      role="button"
      tabIndex={0}
      onKeyDown={(e) => e.key === 'Enter' && onClick && onClick()}
    >
      <div className="platform-card-top">
        <div className="platform-brand-avatar">
          <span className="avatar-text">{iconText || name.substring(0, 2).toUpperCase()}</span>
        </div>
        <span className="platform-category-tag">{category}</span>
      </div>

      <div className="platform-card-main">
        <h4 className="platform-name-title">{name}</h4>
        <p className="platform-descriptor-text">{descriptor}</p>
      </div>

      <div className="platform-card-action">
        <span className="action-label">Compare prices</span>
        <span className="action-arrow">&rarr;</span>
      </div>
    </div>
  );
}
