import React, { useState, useEffect } from 'react';
import { BrowserRouter, Routes, Route, Link } from 'react-router-dom';
import api from './services/api';
import Navbar from './components/Navbar';
import ProtectedRoute from './components/ProtectedRoute';
import Login from './pages/Login';
import Register from './pages/Register';
import Compare from './pages/Compare';
import Dashboard from './pages/Dashboard';
import SearchResults from './pages/SearchResults';
import ProductDetail from './pages/ProductDetail';

export default function App() {
  const [user, setUser] = useState(null);
  const [loading, setLoading] = useState(true);

  // Check existing session on load
  useEffect(() => {
    async function checkAuth() {
      try {
        const res = await api.getCurrentUser();
        if (res.authenticated && res.user) {
          setUser(res.user);
        } else {
          setUser(null);
        }
      } catch (err) {
        setUser(null);
      } finally {
        setLoading(false);
      }
    }

    checkAuth();
  }, []);

  const handleLoginSuccess = (userData) => {
    setUser(userData);
  };

  const handleLogout = async () => {
    try {
      await api.logout();
    } catch (err) {
      // Ignore network error on logout
    } finally {
      setUser(null);
    }
  };

  return (
    <BrowserRouter>
      <div className="app-layout">
        <Navbar user={user} onLogout={handleLogout} />

        <main className="main-content-flow">
          <Routes>
            <Route path="/" element={<Compare user={user} />} />
            <Route path="/search" element={<SearchResults user={user} />} />
            <Route path="/product/:productId" element={<ProductDetail user={user} />} />
            <Route path="/compare" element={<Compare user={user} />} />
            <Route
              path="/login"
              element={<Login onLoginSuccess={handleLoginSuccess} />}
            />
            <Route
              path="/register"
              element={<Register onRegisterSuccess={handleLoginSuccess} />}
            />
            <Route
              path="/dashboard"
              element={
                <ProtectedRoute user={user} loading={loading}>
                  <Dashboard />
                </ProtectedRoute>
              }
            />
            <Route path="*" element={<Compare user={user} />} />
          </Routes>
        </main>

        <footer className="app-footer">
          <div className="container footer-grid">
            <div className="footer-brand-col">
              <div className="footer-brand-title">
                <span className="footer-icon">📊</span>
                <span>FAIRLYTICS</span>
              </div>
              <p className="footer-tagline">
                AI-Based Intelligent Dynamic Pricing With Discount Authenticity Validation.
              </p>
              <p className="footer-subtext">
                Find the real deal. Detect fake discounts. Shop smarter across 16+ marketplaces.
              </p>
            </div>

            <div className="footer-links-col">
              <h5 className="footer-links-heading">Navigation</h5>
              <div className="footer-nav-links">
                <Link to="/search" className="footer-link">Shopping Search</Link>
                <Link to="/compare" className="footer-link">Compare Deals</Link>
                <Link to="/dashboard" className="footer-link">Market Dashboard</Link>
                {!user ? (
                  <>
                    <Link to="/login" className="footer-link">Log In</Link>
                    <Link to="/register" className="footer-link">Create Account</Link>
                  </>
                ) : (
                  <button onClick={handleLogout} className="footer-link footer-btn-logout">
                    Log Out ({user.username})
                  </button>
                )}
              </div>
            </div>
          </div>

          <div className="footer-bottom-bar">
            <div className="container">
              <p>&copy; {new Date().getFullYear()} Fairlytics. All rights reserved.</p>
            </div>
          </div>
        </footer>
      </div>
    </BrowserRouter>
  );
}
