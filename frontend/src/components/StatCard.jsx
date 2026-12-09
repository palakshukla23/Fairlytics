import React from 'react';

export default function StatCard({
  label,
  value,
  subtext,
  icon,
  type = 'total', // 'total' | 'genuine' | 'suspicious'
}) {
  const cardClass =
    type === 'genuine'
      ? 'stat-card-genuine'
      : type === 'suspicious'
      ? 'stat-card-suspicious'
      : '';

  const iconClass =
    type === 'genuine'
      ? ''
      : type === 'suspicious'
      ? ''
      : 'stat-icon-total';

  return (
    <div className={`stat-card ${cardClass}`}>
      <div className={`stat-icon-wrapper ${iconClass}`}>{icon}</div>
      <div>
        <div className="stat-label">{label}</div>
        <div className="stat-value">{value}</div>
        {subtext && <div className="stat-subtext">{subtext}</div>}
      </div>
    </div>
  );
}
