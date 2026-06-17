import React from 'react';
import './TaglineSection.css';

const TaglineSection = () => {
  return (
    <div className="tagline-card">
      <div className="tagline-content">
        <h3> Track. Manage. Grow.</h3>
        <p>StockFlow helps businesses monitor inventory, manage products, and stay organized with a fast, reliable, and scalable inventory management platform.</p>
        <div className="company-badge">
          <span className="powered-by">Powered by</span>
          <span className="company-name">StockFlow</span>
        </div>
      </div>
    </div>
  );
};

export default TaglineSection;
