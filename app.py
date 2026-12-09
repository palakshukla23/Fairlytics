"""
Fairlytics Flask Application.
AI-Based Intelligent Dynamic Pricing With Discount Authenticity Validation.
Exposes both Jinja2 SSR routes and RESTful JSON API endpoints for the React frontend.
"""

import functools
import hashlib
import hmac
import json
import os
import shutil
import sqlite3
import struct
import subprocess
from typing import Any, Dict, List, Optional
from flask import (
    Flask,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_cors import CORS
from werkzeug.security import check_password_hash, generate_password_hash

import database
import engine
import providers

app = Flask(__name__)

# NOTE: Change secret key for production environments
app.secret_key = "fairlytics-dev-secret-key-change-in-production"

# Configure session cookie settings for cross-origin local dev
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"
app.config["SESSION_COOKIE_HTTPONLY"] = True

# Enable CORS for React/Vite development server
CORS(
    app,
    supports_credentials=True,
    origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5000",
        "http://127.0.0.1:5000",
    ],
)

DB_PATH = os.path.join(os.path.dirname(__file__), "fairlytics.db")
DATA_PATH = os.path.join(os.path.dirname(__file__), "data", "products.csv")
PASSWORD_HASH_METHOD = "pbkdf2:sha256"


def error_response(code: str, message: str, status_code: int = 400):
    """Return standardized JSON error response."""
    return jsonify({
        "success": False,
        "error": {
            "code": code,
            "message": message,
        }
    }), status_code


def get_db() -> sqlite3.Connection:
    """Open and return a connection to the SQLite database."""
    return database.get_db(DB_PATH)


def init_db() -> None:
    """Initialize database tables and seed catalog if empty."""
    database.seed_catalog_if_empty(DB_PATH)


_SALSA_STRUCT = struct.Struct("<16I")


def _rotl32(value: int, shift: int) -> int:
    return ((value << shift) & 0xFFFFFFFF) | (value >> (32 - shift))


def _salsa20_8(block: bytes) -> bytes:
    """Apply the Salsa20/8 core mixing function to a 64-byte block."""
    x = list(_SALSA_STRUCT.unpack(block))
    z = x[:]
    for _ in range(4):
        x[4] ^= _rotl32((x[0] + x[12]) & 0xFFFFFFFF, 7)
        x[8] ^= _rotl32((x[4] + x[0]) & 0xFFFFFFFF, 9)
        x[12] ^= _rotl32((x[8] + x[4]) & 0xFFFFFFFF, 13)
        x[0] ^= _rotl32((x[12] + x[8]) & 0xFFFFFFFF, 18)
        x[9] ^= _rotl32((x[5] + x[1]) & 0xFFFFFFFF, 7)
        x[13] ^= _rotl32((x[9] + x[5]) & 0xFFFFFFFF, 9)
        x[1] ^= _rotl32((x[13] + x[9]) & 0xFFFFFFFF, 13)
        x[5] ^= _rotl32((x[1] + x[13]) & 0xFFFFFFFF, 18)
        x[14] ^= _rotl32((x[10] + x[6]) & 0xFFFFFFFF, 7)
        x[2] ^= _rotl32((x[14] + x[10]) & 0xFFFFFFFF, 9)
        x[6] ^= _rotl32((x[2] + x[14]) & 0xFFFFFFFF, 13)
        x[10] ^= _rotl32((x[6] + x[2]) & 0xFFFFFFFF, 18)
        x[3] ^= _rotl32((x[15] + x[11]) & 0xFFFFFFFF, 7)
        x[7] ^= _rotl32((x[3] + x[15]) & 0xFFFFFFFF, 9)
        x[11] ^= _rotl32((x[7] + x[3]) & 0xFFFFFFFF, 13)
        x[15] ^= _rotl32((x[11] + x[7]) & 0xFFFFFFFF, 18)

        x[1] ^= _rotl32((x[0] + x[3]) & 0xFFFFFFFF, 7)
        x[2] ^= _rotl32((x[1] + x[0]) & 0xFFFFFFFF, 9)
        x[3] ^= _rotl32((x[2] + x[1]) & 0xFFFFFFFF, 13)
        x[0] ^= _rotl32((x[3] + x[2]) & 0xFFFFFFFF, 18)
        x[6] ^= _rotl32((x[5] + x[4]) & 0xFFFFFFFF, 7)
        x[7] ^= _rotl32((x[6] + x[5]) & 0xFFFFFFFF, 9)
        x[4] ^= _rotl32((x[7] + x[6]) & 0xFFFFFFFF, 13)
        x[5] ^= _rotl32((x[4] + x[7]) & 0xFFFFFFFF, 18)
        x[11] ^= _rotl32((x[10] + x[9]) & 0xFFFFFFFF, 7)
        x[8] ^= _rotl32((x[11] + x[10]) & 0xFFFFFFFF, 9)
        x[9] ^= _rotl32((x[8] + x[11]) & 0xFFFFFFFF, 13)
        x[10] ^= _rotl32((x[9] + x[8]) & 0xFFFFFFFF, 18)
        x[12] ^= _rotl32((x[15] + x[14]) & 0xFFFFFFFF, 7)
        x[13] ^= _rotl32((x[12] + x[15]) & 0xFFFFFFFF, 9)
        x[14] ^= _rotl32((x[13] + x[12]) & 0xFFFFFFFF, 13)
        x[15] ^= _rotl32((x[14] + x[13]) & 0xFFFFFFFF, 18)
    return _SALSA_STRUCT.pack(*((x[i] + z[i]) & 0xFFFFFFFF for i in range(16)))


def _xor_bytes(a: bytes, b: bytes) -> bytes:
    return (int.from_bytes(a, "little") ^ int.from_bytes(b, "little")).to_bytes(len(a), "little")


def _scrypt_block_mix(block: bytes, r: int) -> bytes:
    x = block[-64:]
    even = []
    odd = []
    for i in range(2 * r):
        x = _salsa20_8(_xor_bytes(x, block[i * 64 : (i + 1) * 64]))
        if i % 2 == 0:
            even.append(x)
        else:
            odd.append(x)
    return b"".join(even + odd)


def _pure_python_scrypt(
    password_bytes: bytes,
    salt_bytes: bytes,
    n: int,
    r: int,
    p: int,
    dklen: int = 64,
) -> bytes:
    """RFC 7914 scrypt fallback for Python builds without hashlib.scrypt (e.g. macOS LibreSSL)."""
    block_size = 128 * r
    b = hashlib.pbkdf2_hmac("sha256", password_bytes, salt_bytes, 1, p * block_size)
    mixed = []
    mask = n - 1
    for i in range(p):
        x = b[i * block_size : (i + 1) * block_size]
        v = []
        for _ in range(n):
            v.append(x)
            x = _scrypt_block_mix(x, r)
        for _ in range(n):
            j = int.from_bytes(x[-64:-56], "little") & mask
            x = _scrypt_block_mix(_xor_bytes(x, v[j]), r)
        mixed.append(x)
    return hashlib.pbkdf2_hmac("sha256", password_bytes, b"".join(mixed), 1, dklen)


def _find_node_binary() -> Optional[str]:
    for candidate in (shutil.which("node"), "/usr/local/bin/node", "/opt/homebrew/bin/node"):
        if candidate and os.path.isfile(candidate) and os.access(candidate, os.X_OK):
            return candidate
    return None


def _verify_scrypt_via_node(
    password: str, salt: str, n: int, r: int, p: int, expected_hex: str
) -> Optional[bool]:
    """Verify scrypt hash via Node's OpenSSL crypto.scryptSync when available."""
    node_bin = _find_node_binary()
    if not node_bin:
        return None
    script = (
        'const fs=require("fs"),c=require("crypto");'
        'const i=JSON.parse(fs.readFileSync(0,"utf8"));'
        'process.stdout.write(c.scryptSync(i.pw,i.salt,64,{N:i.n,r:i.r,p:i.p,maxmem:132*i.n*i.r*i.p}).toString("hex"));'
    )
    payload = json.dumps({"pw": password, "salt": salt, "n": n, "r": r, "p": p})
    try:
        res = subprocess.run(
            [node_bin, "-e", script],
            input=payload,
            capture_output=True,
            text=True,
            timeout=10,
            check=True,
        )
    except (OSError, subprocess.SubprocessError):
        return None
    return hmac.compare_digest(res.stdout.strip(), expected_hex)


def _verify_scrypt_hash(pwhash: str, password: str) -> bool:
    """Verify a Werkzeug scrypt hash when hashlib.scrypt is unavailable."""
    try:
        method_spec, salt, expected_hex = pwhash.split("$", 2)
    except ValueError:
        return False

    parts = method_spec.split(":")
    if parts[0] != "scrypt":
        return False
    if len(parts) == 1:
        n, r, p = 2**15, 8, 1
    elif len(parts) == 4:
        try:
            n, r, p = int(parts[1]), int(parts[2]), int(parts[3])
        except ValueError:
            return False
    else:
        return False

    if n <= 1 or (n & (n - 1)) != 0 or r <= 0 or p <= 0:
        return False

    node_result = _verify_scrypt_via_node(password, salt, n, r, p, expected_hex)
    if node_result is not None:
        return node_result

    derived = _pure_python_scrypt(password.encode(), salt.encode(), n, r, p, dklen=64).hex()
    return hmac.compare_digest(derived, expected_hex)


def _verify_password_hash(pwhash: str, password: str) -> bool:
    """Verify a stored password hash, supporting scrypt even on LibreSSL Python builds."""
    if pwhash.startswith("scrypt") and not hasattr(hashlib, "scrypt"):
        return _verify_scrypt_hash(pwhash, password)
    return check_password_hash(pwhash, password)


def _authenticate_user(username: str, password: str) -> Optional[sqlite3.Row]:
    """Authenticate a user by username and password, migrating legacy scrypt hashes if needed."""
    db = get_db()
    try:
        user = db.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        if user is None or not _verify_password_hash(user["password_hash"], password):
            return None

        if user["password_hash"].startswith("scrypt") and not hasattr(hashlib, "scrypt"):
            upgraded_hash = generate_password_hash(password, method=PASSWORD_HASH_METHOD)
            with db:
                db.execute(
                    "UPDATE users SET password_hash = ? WHERE id = ?",
                    (upgraded_hash, user["id"]),
                )
        return user
    finally:
        db.close()



def get_data():
    """Load and preprocess dataset, generating products.csv if missing."""
    if not os.path.exists(DATA_PATH):
        import generate_dataset
        generate_dataset.generate_dataset(DATA_PATH)
    return engine.load_dataset(DATA_PATH)


def login_required(view):
    """Decorator ensuring user is authenticated in session."""
    @functools.wraps(view)
    def wrapped_view(**kwargs):
        if "user_id" not in session:
            if request.is_json or request.path.startswith("/api/"):
                return jsonify({"error": "Authentication required. Please log in.", "authenticated": False}), 401
            flash("Please log in to access this page.", "warning")
            return redirect(url_for("login"))
        return view(**kwargs)
    return wrapped_view


@app.context_processor
def inject_user_context():
    """Inject user details into Jinja2 templates."""
    return {
        "current_username": session.get("username"),
        "is_logged_in": "user_id" in session,
    }


# ==========================================
# REST API ENDPOINTS (FOR REACT FRONTEND)
# ==========================================

@app.route("/api/auth/register", methods=["POST"])
def api_register():
    """API endpoint for user registration."""
    data = request.get_json(silent=True) or request.form
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""
    confirm_password = data.get("confirm_password") or ""

    if not username or not password:
        return jsonify({"error": "Username and password are required."}), 400

    if confirm_password and password != confirm_password:
        return jsonify({"error": "Passwords do not match."}), 400

    db = get_db()
    try:
        with db:
            cursor = db.execute(
                "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                (username, generate_password_hash(password, method=PASSWORD_HASH_METHOD)),
            )
            user_id = cursor.lastrowid

        session.clear()
        session["user_id"] = user_id
        session["username"] = username

        return jsonify({
            "message": "Registration successful!",
            "user": {"id": user_id, "username": username},
        }), 201
    except sqlite3.IntegrityError:
        return jsonify({"error": "Username already exists. Please choose another."}), 409
    finally:
        db.close()


@app.route("/api/auth/login", methods=["POST"])
def api_login():
    """API endpoint for user login."""
    data = request.get_json(silent=True) or request.form
    username = (data.get("username") or "").strip()
    password = data.get("password") or ""

    if not username or not password:
        return jsonify({"error": "Please enter both username and password."}), 400

    user = _authenticate_user(username, password)
    if user is None:
        return jsonify({"error": "Invalid username or password."}), 401

    session.clear()
    session["user_id"] = user["id"]
    session["username"] = user["username"]

    return jsonify({
        "message": f"Welcome back, {user['username']}!",
        "user": {"id": user["id"], "username": user["username"]},
    }), 200


@app.route("/api/auth/logout", methods=["GET", "POST"])
def api_logout():
    """API endpoint for user logout."""
    session.clear()
    return jsonify({"message": "Logged out successfully.", "authenticated": False}), 200


@app.route("/api/auth/me", methods=["GET"])
def api_auth_me():
    """Check current authenticated session status."""
    if "user_id" in session:
        return jsonify({
            "authenticated": True,
            "user": {
                "id": session["user_id"],
                "username": session.get("username"),
            },
        }), 200
    return jsonify({"authenticated": False, "user": None}), 200


@app.route("/api/provider-info", methods=["GET"])
def api_provider_info():
    """Return active marketplace data provider mode and label."""
    provider = providers.get_data_provider()
    return jsonify({
        "success": True,
        "source_mode": provider.source_mode,
        "source_label": provider.source_label,
    }), 200


@app.route("/api/search", methods=["GET"])
def api_search():
    """
    Search product catalog with filtering, sorting, and pagination.
    GET /api/search?q=lipstick&platform=Nykaa&sort=price_asc&page=1&limit=12
    """
    q = (request.args.get("q") or "").strip()
    category = (request.args.get("category") or "").strip()
    platform = (request.args.get("platform") or "").strip()
    min_price = request.args.get("min_price")
    max_price = request.args.get("max_price")
    min_discount = request.args.get("min_discount")
    verdict = (request.args.get("verdict") or "").strip()
    sort = (request.args.get("sort") or "relevance").strip()

    try:
        page = max(1, int(request.args.get("page", 1)))
    except (ValueError, TypeError):
        page = 1

    try:
        limit = max(1, min(100, int(request.args.get("limit", 12))))
    except (ValueError, TypeError):
        limit = 12

    # Save to user search history if authenticated
    if "user_id" in session and q:
        try:
            database.record_search_query(session["user_id"], q)
        except Exception:
            pass

    provider = providers.get_data_provider()
    filters = {
        "category": category,
        "platform": platform,
        "min_price": min_price,
        "max_price": max_price,
        "min_discount": min_discount,
        "verdict": verdict,
    }

    try:
        results = provider.search_products(
            query=q,
            filters=filters,
            page=page,
            limit=limit,
            sort=sort,
        )
        return jsonify({
            "success": True,
            "query": q,
            **results,
        }), 200
    except Exception as e:
        app.logger.error(f"Search API error: {e}", exc_info=True)
        return error_response("SEARCH_ERROR", "An error occurred while searching products.", 500)


@app.route("/api/search/suggestions", methods=["GET"])
def api_search_suggestions():
    """Autocomplete search suggestions."""
    q = (request.args.get("q") or "").strip()
    try:
        limit = max(1, min(20, int(request.args.get("limit", 6))))
    except (ValueError, TypeError):
        limit = 6

    provider = providers.get_data_provider()
    suggestions = provider.get_suggestions(query=q, limit=limit)
    return jsonify({
        "success": True,
        "query": q,
        "suggestions": suggestions,
    }), 200


@app.route("/api/products/<path:product_id>", methods=["GET"])
def api_product_detail(product_id: str):
    """Retrieve full product details with all evaluated platform listings."""
    clean_id = product_id.strip()
    if clean_id.endswith("/listings"):
        clean_id = clean_id[:-9].strip()

    provider = providers.get_data_provider()
    prod = provider.get_product(clean_id)
    if not prod:
        return error_response("PRODUCT_NOT_FOUND", "Product not found.", 404)

    return jsonify({
        "success": True,
        "product": prod,
    }), 200


@app.route("/api/products/<path:product_id>/listings", methods=["GET"])
def api_product_listings(product_id: str):
    """Retrieve all platform listings for a product."""
    provider = providers.get_data_provider()
    prod = provider.get_product(product_id.strip())
    if not prod:
        return error_response("PRODUCT_NOT_FOUND", "Product not found.", 404)

    listings = prod.get("listings", [])
    return jsonify({
        "success": True,
        "product_id": prod["id"],
        "product_name": prod["product_name"],
        "listings": listings,
        "count": len(listings),
        "best_deal": prod.get("best_deal"),
        "best_genuine_deal": prod.get("best_genuine_deal"),
        "lowest_price": prod.get("lowest_price"),
    }), 200


@app.route("/api/categories", methods=["GET"])
def api_categories():
    """Retrieve available categories with product counts."""
    provider = providers.get_data_provider()
    categories = provider.get_categories()
    return jsonify({
        "success": True,
        "categories": categories,
    }), 200


@app.route("/api/platforms", methods=["GET"])
def api_platforms():
    """Retrieve all supported marketplace platforms."""
    provider = providers.get_data_provider()
    plat_list = provider.get_platforms()
    return jsonify({
        "success": True,
        "platforms": plat_list,
    }), 200


@app.route("/api/history/searches", methods=["GET"])
def api_history_searches():
    """Retrieve recent searches for authenticated user."""
    if "user_id" not in session:
        return jsonify({"success": True, "searches": []}), 200
    searches = database.get_user_search_history(session["user_id"])
    return jsonify({
        "success": True,
        "searches": searches,
    }), 200


@app.route("/api/history/comparisons", methods=["GET"])
def api_history_comparisons():
    """Retrieve recent price comparison events for authenticated user."""
    if "user_id" not in session:
        return jsonify({"success": True, "comparisons": []}), 200
    comps = database.get_user_comparison_history(session["user_id"])
    return jsonify({
        "success": True,
        "comparisons": comps,
    }), 200


@app.route("/api/products", methods=["GET"])
def api_products():
    """Get list of all available products with rich metadata and featured items for comparison."""
    df = get_data()
    products = engine.list_products(df)

    items = []
    featured_items = []

    featured_order = [
        "Maybelline New York Super Stay Matte Ink Liquid Lipstick",
        "Lakmé 9 to 5 Primer + Matte Lip Color",
        "Sukkhi Women's Gold Plated Necklace Set",
        "Zaveri Pearls Kundan Choker Necklace Set",
    ]

    provider = providers.get_data_provider()

    for prod in products:
        results = engine.compare_prices(df, prod)
        if not results:
            continue
        eval_deal = engine.evaluate_product_listings(results)
        best = eval_deal["best_deal"]
        first_row = results[0]

        is_feat = prod in featured_order

        item_obj = {
            "product_name": prod,
            "category": first_row.get("category", "Beauty"),
            "brand": first_row.get("brand", ""),
            "image": first_row.get("image", ""),
            "rating": first_row.get("rating", 4.5),
            "description": first_row.get("description", ""),
            "product_url": best.get("product_url") if best and best.get("product_url") else first_row.get("product_url", ""),
            "best_price": best["price"] if best else min(r["price"] for r in results),
            "mrp": best["mrp"] if best else results[0]["mrp"],
            "discount_pct": best["discount_pct"] if best else results[0]["discount_pct"],
            "platform": best["platform"] if best else results[0]["platform"],
            "verdict": best["verdict"] if best else "Genuine",
            "mrp_multiple": best.get("mrp_multiple", 1.0) if best else 1.0,
            "reason": best.get("reason", "") if best else "",
            "is_genuine_deal": best.get("is_genuine_deal", True) if best else True,
            "badge_label": best.get("badge_label", "Best Genuine Deal") if best else "Best Genuine Deal",
            "listings_count": len(results),
            "platforms": [r["platform"] for r in results],
            "is_featured": is_feat,
        }
        items.append(item_obj)
        if is_feat:
            featured_items.append(item_obj)

    featured_items.sort(
        key=lambda x: featured_order.index(x["product_name"]) if x["product_name"] in featured_order else 99
    )

    return jsonify({
        "products": products,
        "items": items,
        "featured": featured_items,
        "count": len(products),
        "source_mode": provider.source_mode,
        "source_label": provider.source_label,
    }), 200


@app.route("/api/compare", methods=["POST"])
def api_compare_post():
    """Compare product pricing across platforms via POST."""
    data = request.get_json(silent=True) or request.form
    product_name = (data.get("product_name") or "").strip()

    if not product_name:
        return error_response("INVALID_INPUT", "Product name is required for price comparison.", 400)

    df = get_data()
    results = engine.compare_prices(df, product_name)
    eval_deal = engine.evaluate_product_listings(results)

    # Record history if user is logged in
    if "user_id" in session and results:
        try:
            prod_lookup = providers.get_data_provider().get_product(product_name)
            p_id = prod_lookup["id"] if prod_lookup else 0
            database.record_comparison_event(session["user_id"], p_id, product_name)
        except Exception:
            pass

    return jsonify({
        "product_name": product_name,
        "listings": eval_deal["all_listings"],
        "best_deal": eval_deal["best_deal"],
        "best_genuine_deal": eval_deal["best_genuine_deal"],
        "lowest_price": eval_deal["lowest_price"],
        "total_listings": len(results),
    }), 200


@app.route("/api/compare/<path:product_name>", methods=["GET"])
def api_compare(product_name: str):
    """JSON API endpoint for price comparison of a given product via GET."""
    clean_name = product_name.strip()
    df = get_data()
    results = engine.compare_prices(df, clean_name)
    eval_deal = engine.evaluate_product_listings(results)

    if "user_id" in session and results:
        try:
            prod_lookup = providers.get_data_provider().get_product(clean_name)
            p_id = prod_lookup["id"] if prod_lookup else 0
            database.record_comparison_event(session["user_id"], p_id, clean_name)
        except Exception:
            pass

    return jsonify({
        "product_name": clean_name,
        "listings": eval_deal["all_listings"],
        "best_deal": eval_deal["best_deal"],
        "best_genuine_deal": eval_deal["best_genuine_deal"],
        "lowest_price": eval_deal["lowest_price"],
        "total_listings": len(results),
    })


@app.route("/api/dashboard", methods=["GET"])
@login_required
def api_dashboard():
    """API endpoint aggregating marketplace authenticity stats, user history, and product deals."""
    provider = providers.get_data_provider()
    stats = provider.get_catalog_stats()

    recent_searches = []
    recent_comparisons = []
    if "user_id" in session:
        recent_searches = database.get_user_search_history(session["user_id"], limit=8)
        recent_comparisons = database.get_user_comparison_history(session["user_id"], limit=8)

    df = get_data()
    products = engine.list_products(df)
    product_summaries = []
    best_genuine_deals = []

    for prod in products[:30]:  # Top 30 summary items for dashboard view
        results = engine.compare_prices(df, prod)
        if not results:
            continue
        eval_deal = engine.evaluate_product_listings(results)
        best = eval_deal["best_deal"]

        prod_summary = {
            "product_name": prod,
            "category": results[0]["category"] if results else "N/A",
            "listings_count": len(results),
            "best_price": best["price"] if best else None,
            "best_platform": best["platform"] if best else None,
            "is_best_genuine": best.get("is_genuine_deal", False) if best else False,
            "best_note": best.get("note") if best else None,
            "badge_label": best.get("badge_label") if best else None,
        }
        product_summaries.append(prod_summary)

        if best and best.get("is_genuine_deal"):
            best_genuine_deals.append({
                "product_name": prod,
                "platform": best["platform"],
                "price": best["price"],
                "mrp": best["mrp"],
                "discount_pct": best["discount_pct"],
            })

    return jsonify({
        "stats": stats,
        "recent_searches": recent_searches,
        "recent_comparisons": recent_comparisons,
        "best_genuine_deals": best_genuine_deals[:10],
        "product_summaries": product_summaries,
    }), 200



# ==========================================
# JINJA2 SSR ROUTES (BACKWARD COMPATIBILITY)
# ==========================================

@app.route("/")
def index():
    """Root route: redirect to compare if authenticated, else to login."""
    if "user_id" in session:
        return redirect(url_for("compare"))
    return redirect(url_for("login"))


@app.route("/register", methods=["GET", "POST"])
def register():
    """User registration view (HTML & JSON dual support)."""
    if request.is_json:
        return api_register()

    if "user_id" in session:
        return redirect(url_for("compare"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        if not username or not password:
            flash("Username and password are required.", "error")
            return render_template("register.html")

        if confirm_password and password != confirm_password:
            flash("Passwords do not match.", "error")
            return render_template("register.html")

        db = get_db()
        try:
            with db:
                db.execute(
                    "INSERT INTO users (username, password_hash) VALUES (?, ?)",
                    (username, generate_password_hash(password, method=PASSWORD_HASH_METHOD)),
                )
            flash("Registration successful! Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("Username already exists. Please choose a different one.", "error")
            return render_template("register.html")
        finally:
            db.close()

    return render_template("register.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    """User login view (HTML & JSON dual support)."""
    if request.is_json:
        return api_login()

    if "user_id" in session:
        return redirect(url_for("compare"))

    if request.method == "POST":
        username = request.form.get("username", "").strip()
        password = request.form.get("password", "")

        if not username or not password:
            flash("Please enter both username and password.", "error")
            return render_template("login.html")

        user = _authenticate_user(username, password)
        if user is None:
            flash("Invalid username or password.", "error")
            return render_template("login.html")

        session.clear()
        session["user_id"] = user["id"]
        session["username"] = user["username"]
        flash(f"Welcome back, {user['username']}!", "success")
        return redirect(url_for("compare"))

    return render_template("login.html")


@app.route("/logout", methods=["GET", "POST"])
def logout():
    """Log out current user."""
    session.clear()
    if request.is_json:
        return jsonify({"message": "Logged out successfully.", "authenticated": False}), 200
    flash("You have been successfully logged out.", "info")
    return redirect(url_for("login"))


@app.route("/compare", methods=["GET", "POST"])
@login_required
def compare():
    """Product price comparison and discount authenticity analysis."""
    df = get_data()
    products = engine.list_products(df)
    selected_product = None
    results = None
    best = None

    if request.method == "POST":
        selected_product = request.form.get("product_name", "").strip()
        if selected_product:
            results = engine.compare_prices(df, selected_product)
            best = engine.best_deal(results)
        else:
            flash("Please select a valid product to compare.", "warning")

    return render_template(
        "compare.html",
        products=products,
        selected_product=selected_product,
        results=results,
        best_deal=best,
    )


@app.route("/dashboard")
@login_required
def dashboard():
    """Dashboard view aggregating overall market authenticity stats and product deals."""
    df = get_data()
    products = engine.list_products(df)

    total_listings = 0
    genuine_count = 0
    suspicious_count = 0
    product_summaries = []

    for prod in products:
        results = engine.compare_prices(df, prod)
        prod_best = engine.best_deal(results)

        prod_total = len(results)
        total_listings += prod_total

        for r in results:
            if r.get("verdict") == "Genuine":
                genuine_count += 1
            else:
                suspicious_count += 1

        product_summaries.append({
            "product_name": prod,
            "category": results[0]["category"] if results else "N/A",
            "listings_count": prod_total,
            "best_price": prod_best["price"] if prod_best else None,
            "best_platform": prod_best["platform"] if prod_best else None,
            "is_best_genuine": (prod_best.get("verdict") == "Genuine") if prod_best else False,
            "best_note": prod_best.get("note") if prod_best else None,
        })

    stats = {
        "total_listings": total_listings,
        "genuine_count": genuine_count,
        "suspicious_count": suspicious_count,
    }

    return render_template(
        "dashboard.html",
        stats=stats,
        product_summaries=product_summaries,
    )


if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=5000, debug=True)
