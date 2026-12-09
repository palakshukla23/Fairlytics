/**
 * Centralized API service for Fairlytics frontend.
 * Communicates with Flask backend using session-aware fetch.
 */

const API_BASE = import.meta.env.VITE_API_URL || 'http://127.0.0.1:5000';

async function request(endpoint, options = {}) {
  const url = `${API_BASE}${endpoint}`;
  const headers = {
    'Content-Type': 'application/json',
    ...(options.headers || {}),
  };

  const config = {
    ...options,
    headers,
    credentials: 'include', // Ensures Flask session cookies are sent/received cross-origin
  };

  try {
    const response = await fetch(url, config);
    const data = await response.json().catch(() => ({}));

    if (!response.ok) {
      const errorMessage =
        (data.error && data.error.message) ||
        data.error ||
        data.message ||
        `Request failed with status ${response.status}`;
      const error = new Error(errorMessage);
      error.status = response.status;
      error.data = data;
      throw error;
    }

    return data;
  } catch (err) {
    if (!err.status && err.message === 'Failed to fetch') {
      const netErr = new Error('Cannot connect to Fairlytics backend. Ensure Flask server is running at ' + API_BASE);
      netErr.status = 0;
      throw netErr;
    }
    throw err;
  }
}

export const api = {
  // Authentication
  async register(username, password, confirmPassword) {
    return request('/api/auth/register', {
      method: 'POST',
      body: JSON.stringify({
        username,
        password,
        confirm_password: confirmPassword,
      }),
    });
  },

  async login(username, password) {
    return request('/api/auth/login', {
      method: 'POST',
      body: JSON.stringify({ username, password }),
    });
  },

  async logout() {
    return request('/api/auth/logout', {
      method: 'POST',
    });
  },

  async getCurrentUser() {
    return request('/api/auth/me', {
      method: 'GET',
    });
  },

  // Products and Catalog
  async getProducts() {
    return request('/api/products', {
      method: 'GET',
    });
  },

  async getProductDetail(productId) {
    return request(`/api/products/${encodeURIComponent(productId)}`, {
      method: 'GET',
    });
  },

  async getProductListings(productId) {
    return request(`/api/products/${encodeURIComponent(productId)}/listings`, {
      method: 'GET',
    });
  },

  // Search Engine & Autocomplete
  async searchProducts({
    q = '',
    category = '',
    platform = '',
    min_price = '',
    max_price = '',
    min_discount = '',
    verdict = '',
    sort = 'relevance',
    page = 1,
    limit = 12,
  } = {}) {
    const params = new URLSearchParams();
    if (q) params.append('q', q);
    if (category && category !== 'all') params.append('category', category);
    if (platform && platform !== 'all') params.append('platform', platform);
    if (min_price) params.append('min_price', min_price);
    if (max_price) params.append('max_price', max_price);
    if (min_discount) params.append('min_discount', min_discount);
    if (verdict && verdict !== 'all') params.append('verdict', verdict);
    if (sort) params.append('sort', sort);
    if (page) params.append('page', page);
    if (limit) params.append('limit', limit);

    return request(`/api/search?${params.toString()}`, {
      method: 'GET',
    });
  },

  async getSearchSuggestions(query, limit = 6) {
    if (!query || !query.trim()) return { suggestions: [] };
    const params = new URLSearchParams({ q: query.trim(), limit });
    return request(`/api/search/suggestions?${params.toString()}`, {
      method: 'GET',
    });
  },

  // Metadata
  async getCategories() {
    return request('/api/categories', {
      method: 'GET',
    });
  },

  async getPlatforms() {
    return request('/api/platforms', {
      method: 'GET',
    });
  },

  async getProviderInfo() {
    return request('/api/provider-info', {
      method: 'GET',
    });
  },

  // Comparison
  async compareProduct(productName) {
    return request('/api/compare', {
      method: 'POST',
      body: JSON.stringify({ product_name: productName }),
    });
  },

  // History & Dashboard
  async getDashboard() {
    return request('/api/dashboard', {
      method: 'GET',
    });
  },

  async getSearchHistory() {
    return request('/api/history/searches', {
      method: 'GET',
    });
  },

  async getComparisonHistory() {
    return request('/api/history/comparisons', {
      method: 'GET',
    });
  },
};

export default api;
