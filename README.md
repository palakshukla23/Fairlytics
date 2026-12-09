# Fairlytics — AI-Based Intelligent Dynamic Pricing & Discount Authenticity Validation

**Fairlytics** is a full-stack dynamic pricing intelligence and fake discount detection platform. Built with **React + Vite** on the frontend and **Python + Flask + SQLite + Pandas** on the backend, Fairlytics helps consumers identify genuine price drops versus fake or inflated MRP markups across leading e-commerce platforms (*Amazon, Flipkart, Nykaa, Myntra, Meesho, Ajio*).

> **Tagline:** *Compare Before You Buy.*  
> **Mission:** *Find the real deal. Detect fake discounts. Shop smarter.*

---

## Target Architecture

```
React + Vite Frontend (http://localhost:5173)
        │
        ▼ (Session-Aware JSON API / CORS)
Flask REST API Backend (http://127.0.0.1:5000)
        │
        ▼
Fairlytics Validation Engine (engine.py)
        │
        ▼
Pandas Dataset (data/products.csv) + SQLite Auth (fairlytics.db)
```

---

## Project Structure & File Roles

| File / Directory | Role & Description |
| :--- | :--- |
| `app.py` | Flask backend application: SQLite session-based user authentication, CORS configuration, REST API endpoints (`/api/auth/*`, `/api/products`, `/api/compare`, `/api/dashboard`), and Jinja2 SSR fallback routes. |
| `engine.py` | Core algorithmic and pricing intelligence engine: dataset preprocessing, MRP multiple and discount validation, cross-platform price comparison, and best deal calculation. Completely decoupled from web frameworks. |
| `generate_dataset.py` | Simulates multi-platform e-commerce pricing data with genuine and artificially inflated MRP markups. |
| `requirements.txt` | Python dependency specifications (`Flask>=2.2`, `pandas>=1.5`, `Werkzeug>=2.2`, `Flask-Cors>=3.0`). |
| `data/products.csv` | Simulated multi-platform product listings across Amazon, Flipkart, Nykaa, Myntra, Meesho, and Ajio. |
| **`frontend/`** | **Primary React + Vite SPA Frontend** |
| `frontend/src/App.jsx` | Main application router, session persistence lifecycle, and protected route wrapper. |
| `frontend/src/services/api.js` | Centralized session-aware API client communicating with Flask backend via `credentials: 'include'`. |
| `frontend/src/styles/index.css` | Comprehensive design system and responsive stylesheet with zero external CDN dependencies. |
| `frontend/src/components/` | Reusable UI components: `Navbar`, `ProductSelector`, `BestDealCard`, `ComparisonTable`, `StatCard`, `LoadingSpinner`, `ProtectedRoute`. |
| `frontend/src/pages/` | Application views: `Login`, `Register`, `Compare`, `Dashboard`. |
| `templates/` & `static/` | Preserved Jinja2 SSR views and styling for backward compatibility. |

---

## Quick Start Guide

### Step 1: Install Python Dependencies & Generate Dataset

```powershell
# In project root (D:\Fairlytics_1)
python -m pip install -r requirements.txt
python generate_dataset.py
```

### Step 2: Start Flask Backend (Terminal 1)

```powershell
# Terminal 1 (Backend)
python app.py
```
> Flask runs on **`http://127.0.0.1:5000`**

### Step 3: Install Frontend Dependencies & Start React App (Terminal 2)

```powershell
# Terminal 2 (Frontend)
cd frontend
npm install
npm run dev
```
> React/Vite runs on **`http://localhost:5173`**

Open **`http://localhost:5173`** in your browser to start comparing deals!

---

## Tuning Validation Thresholds

Fairlytics calculates discount authenticity using two primary thresholds configured in `engine.py`:

```python
# Constants at the top of engine.py
SUSPICIOUS_DISCOUNT_THRESHOLD = 45.0   # Maximum realistic discount percentage (%)
MAX_REALISTIC_MRP_MULTIPLE = 1.8       # Maximum realistic MRP-to-price multiple (x)
```

### Authenticity Logic:

1. **`discount_pct`**: Recomputed directly as `((mrp - price) / mrp) * 100`. If `discount_pct >= SUSPICIOUS_DISCOUNT_THRESHOLD` (45.0%), the discount is marked as **Suspicious**.
2. **`mrp_multiple`**: Computed as `mrp / price`. If `mrp_multiple >= MAX_REALISTIC_MRP_MULTIPLE` (1.8x), the listing is flagged as an **Inflated MRP markup** and marked **Suspicious**.
3. **Defensive Validation**: Zero or negative values, or prices exceeding the listed MRP (`price > mrp`), are flagged as **Suspicious** without crashing.
4. **Best Deal Recommendation**: Identifies the lowest selling price strictly among listings with a **Genuine** verdict. If all listings are suspicious, it falls back to the lowest overall price and displays a clear disclaimer warning the consumer.
