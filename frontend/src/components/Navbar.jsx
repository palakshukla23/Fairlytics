import React, { useState, useEffect } from 'react';
import { Link, NavLink, useNavigate } from 'react-router-dom';
import api from '../services/api';

export default function Navbar({ user, onLogout }) {
  const [mobileMenuOpen, setMobileMenuOpen] = useState(false);
  const [sourceLabel, setSourceLabel] = useState('Demo marketplace data');
  const navigate = useNavigate();

  useEffect(() => {
    async function checkProvider() {
      try {
        const info = await api.getProviderInfo();
        if (info.source_label) {
          setSourceLabel(info.source_label);
        }
      } catch {
        // Fallback default
      }
    }
    checkProvider();
  }, []);

  const handleLogoutClick = async () => {
    setMobileMenuOpen(false);
    await onLogout();
    navigate('/login');
  };

  const closeMenu = () => setMobileMenuOpen(false);

  return (
    <header className="navbar">
      <div className="container nav-container">
        <Link to="/" className="nav-brand" onClick={closeMenu}>
          <div className="brand-icon-box">📊</div>
          <div>
            <span className="brand-name">Fairlytics</span>
            <span className="brand-badge" style={{ marginLeft: '8px' }}>AI Pricing</span>
          </div>
        </Link>

        {/* Global Demo/Live Provider Badge */}
        <div className="nav-provider-pill" title="Live/Demo Marketplace Provider Status">
          <span className="pill-dot"></span>
          <span className="pill-text">{sourceLabel}</span>
        </div>

        <button
          className="nav-mobile-toggle"
          onClick={() => setMobileMenuOpen(!mobileMenuOpen)}
          aria-label="Toggle navigation menu"
        >
          {mobileMenuOpen ? '✕' : '☰'}
        </button>

        <nav className={`nav-menu ${mobileMenuOpen ? 'open' : ''}`}>
          <NavLink
            to="/search"
            className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}
            onClick={closeMenu}
          >
            🔍 Search Engine
          </NavLink>
          <NavLink
            to="/compare"
            className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}
            onClick={closeMenu}
          >
            Compare Deals
          </NavLink>
          <NavLink
            to="/dashboard"
            className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}
            onClick={closeMenu}
          >
            Dashboard
          </NavLink>

          {user ? (
            <>
              <div className="user-badge">
                <span>👤</span>
                <span>{user.username}</span>
              </div>
              <button onClick={handleLogoutClick} className="btn-logout">
                Logout
              </button>
            </>
          ) : (
            <>
              <NavLink
                to="/login"
                className={({ isActive }) => `nav-link ${isActive ? 'active' : ''}`}
                onClick={closeMenu}
              >
                Log In
              </NavLink>
              <NavLink
                to="/register"
                className={({ isActive }) => `btn btn-sm btn-primary ${isActive ? 'active' : ''}`}
                onClick={closeMenu}
                style={{ color: '#ffffff' }}
              >
                Get Started
              </NavLink>
            </>
          )}
        </nav>
      </div>
    </header>
  );
}
