import React from 'react';

export default function LoadingSpinner({ message = 'Analyzing pricing data...' }) {
  return (
    <div className="spinner-container">
      <div className="spinner"></div>
      <p className="spinner-text">{message}</p>
    </div>
  );
}
