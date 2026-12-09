"""
Fairlytics Database Management & SQLite Catalogue Initialization.
Handles schema creation, relational catalogue querying, indexing, and deterministic seeding.
"""

import csv
import os
import sqlite3
from typing import Any, Dict, List, Optional
import catalog_data

DB_PATH = os.path.join(os.path.dirname(__file__), "fairlytics.db")
DATA_DIR = os.path.join(os.path.dirname(__file__), "data")
CSV_PATH = os.path.join(DATA_DIR, "products.csv")


def get_db(db_path: str = DB_PATH) -> sqlite3.Connection:
    """Open and return a connection to the SQLite database with row_factory enabled."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(db_path: str = DB_PATH) -> None:
    """Initialize all required SQLite tables and indexes."""
    conn = get_db(db_path)
    with conn:
        # 1. Users table (preserve existing authentication)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 2. Categories table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS categories (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT UNIQUE NOT NULL,
                slug TEXT UNIQUE NOT NULL
            )
        """)

        # 3. Products table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS products (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_name TEXT NOT NULL,
                brand TEXT NOT NULL,
                category TEXT NOT NULL,
                subcategory TEXT,
                description TEXT,
                image_url TEXT,
                local_image TEXT,
                rating REAL DEFAULT 4.5,
                review_count INTEGER DEFAULT 0,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 4. Platform Listings table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS platform_listings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                product_id INTEGER NOT NULL REFERENCES products(id) ON DELETE CASCADE,
                platform TEXT NOT NULL,
                seller TEXT,
                mrp REAL NOT NULL,
                price REAL NOT NULL,
                discount_pct REAL NOT NULL,
                product_url TEXT DEFAULT '',
                availability TEXT DEFAULT 'In Stock',
                last_checked TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                source_type TEXT DEFAULT 'demo'
            )
        """)

        # 5. Search History table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS search_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                query TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # 6. Comparison History table
        conn.execute("""
            CREATE TABLE IF NOT EXISTS comparison_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER REFERENCES users(id) ON DELETE CASCADE,
                product_id INTEGER REFERENCES products(id) ON DELETE CASCADE,
                product_name TEXT NOT NULL,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Indexes for fast search, filter, and platform lookup
        conn.execute("CREATE INDEX IF NOT EXISTS idx_products_name ON products(product_name)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_products_brand ON products(brand)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_products_category ON products(category)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_platform_listings_pid ON platform_listings(product_id)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_platform_listings_plat ON platform_listings(platform)")
        conn.execute("CREATE INDEX IF NOT EXISTS idx_platform_listings_price ON platform_listings(price)")

    conn.close()


def get_marketplace_search_url(platform: str, product_name: str) -> str:
    """
    Generate legitimate marketplace search URL for the product when specific product page is unverified.
    Never invents fake ASINs or fake IDs.
    """
    import urllib.parse
    q = urllib.parse.quote_plus(product_name.strip())
    p_lower = platform.strip().lower()

    if "amazon" in p_lower:
        return f"https://www.amazon.in/s?k={q}"
    elif "flipkart" in p_lower:
        return f"https://www.flipkart.com/search?q={q}"
    elif "myntra" in p_lower:
        return f"https://www.myntra.com/{q}"
    elif "nykaa fashion" in p_lower:
        return f"https://www.nykaafashion.com/catalogsearch/result/?q={q}"
    elif "nykaa" in p_lower:
        return f"https://www.nykaa.com/search/result/?q={q}"
    elif "ajio" in p_lower:
        return f"https://www.ajio.com/search/?text={q}"
    elif "meesho" in p_lower:
        return f"https://www.meesho.com/search?q={q}"
    elif "croma" in p_lower:
        return f"https://www.croma.com/searchB?q={q}%3Arelevance"
    elif "reliance" in p_lower:
        return f"https://www.reliancedigital.in/search?q={q}"
    elif "tatacliq" in p_lower or "tata cliq" in p_lower:
        return f"https://www.tatacliq.com/search/?searchCategory=all&text={q}"
    elif "purplle" in p_lower:
        return f"https://www.purplle.com/search?q={q}"
    elif "nike" in p_lower:
        return f"https://www.nike.com/in/w?q={q}"
    elif "adidas" in p_lower:
        return f"https://www.adidas.co.in/search?q={q}"
    elif "h&m" in p_lower or "hm" in p_lower:
        return f"https://www2.hm.com/en_in/search-results.html?q={q}"
    elif "zara" in p_lower:
        return f"https://www.zara.com/in/en/search?searchTerm={q}"
    elif "oneplus" in p_lower:
        return f"https://www.oneplus.in/search?q={q}"
    elif "samsung" in p_lower:
        return f"https://www.samsung.com/in/search/?searchvalue={q}"
    elif "mi" in p_lower:
        return f"https://www.mi.com/in/search?keyword={q}"
    elif "dell" in p_lower:
        return f"https://www.dell.com/en-in/search/{q}"
    elif "giva" in p_lower:
        return f"https://www.giva.co/search?q={q}"
    else:
        return f"https://www.google.com/search?q={urllib.parse.quote_plus(platform + ' ' + product_name)}"


def export_csv_catalog(catalog_items: List[Dict[str, Any]], target_csv: str = CSV_PATH) -> None:
    """Synchronize flat products.csv for backward compatibility with existing engine scripts."""
    os.makedirs(os.path.dirname(target_csv), exist_ok=True)
    fieldnames = [
        "product_name", "category", "brand", "image", "rating",
        "description", "product_url", "platform", "mrp", "price", "discount_pct"
    ]

    with open(target_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        for prod in catalog_items:
            p_name = prod["product_name"]
            cat = prod["category"]
            brand = prod.get("brand", "")
            img = prod.get("local_image", "")
            rating = prod.get("rating", 4.5)
            desc = prod.get("description", "")

            for lst in prod.get("listings", []):
                mrp = float(lst["mrp"])
                price = float(lst["price"])
                disc = round(((mrp - price) / mrp) * 100.0, 2) if mrp > 0 and price <= mrp else 0.0
                prod_url = lst.get("product_url") or get_marketplace_search_url(lst["platform"], p_name)

                writer.writerow({
                    "product_name": p_name,
                    "category": cat,
                    "brand": brand,
                    "image": img,
                    "rating": rating,
                    "description": desc,
                    "product_url": prod_url,
                    "platform": lst["platform"],
                    "mrp": mrp,
                    "price": price,
                    "discount_pct": disc,
                })


def seed_catalog_if_empty(db_path: str = DB_PATH, force: bool = False) -> None:
    """Populate database with full catalog if not already populated."""
    init_db(db_path)
    conn = get_db(db_path)

    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) as cnt FROM products")
    row = cursor.fetchone()
    count = row["cnt"] if row else 0

    if not force and count == len(catalog_data.TOTAL_PRODUCTS_CATALOG):
        conn.close()
        # Verify CSV exists
        if not os.path.exists(CSV_PATH):
            export_csv_catalog(catalog_data.TOTAL_PRODUCTS_CATALOG, CSV_PATH)
        return

    # Seed categories
    with conn:
        conn.execute("DELETE FROM categories")
        for cat in catalog_data.CATEGORIES_DATA:
            conn.execute(
                "INSERT OR IGNORE INTO categories (name, slug) VALUES (?, ?)",
                (cat["name"], cat["slug"]),
            )

        # Clear existing partial products to re-seed cleanly
        conn.execute("DELETE FROM platform_listings")
        conn.execute("DELETE FROM products")
        try:
            conn.execute("DELETE FROM sqlite_sequence WHERE name IN ('products', 'platform_listings')")
        except sqlite3.OperationalError:
            pass

        for item in catalog_data.TOTAL_PRODUCTS_CATALOG:
            product_id = item.get("id")
            cur = conn.execute("""
                INSERT INTO products (
                    id, product_name, brand, category, subcategory, description,
                    image_url, local_image, rating, review_count
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                product_id,
                item["product_name"],
                item["brand"],
                item["category"],
                item.get("subcategory", ""),
                item.get("description", ""),
                f"/products/{item.get('local_image', 'ceramides-moisturizer.svg')}",
                item.get("local_image", "ceramides-moisturizer.svg"),
                item.get("rating", 4.5),
                item.get("review_count", 1500),
            ))

            for lst in item.get("listings", []):
                mrp = float(lst["mrp"])
                price = float(lst["price"])
                discount_pct = round(((mrp - price) / mrp) * 100.0, 2) if mrp > 0 and price <= mrp else 0.0
                prod_url = lst.get("product_url") or get_marketplace_search_url(lst["platform"], item["product_name"])

                conn.execute("""
                    INSERT INTO platform_listings (
                        product_id, platform, seller, mrp, price,
                        discount_pct, product_url, availability, source_type
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    product_id,
                    lst["platform"],
                    lst.get("seller", "Verified Marketplace Retailer"),
                    mrp,
                    price,
                    discount_pct,
                    prod_url,
                    lst.get("availability", "In Stock"),
                    "demo",
                ))

    conn.close()

    # Also export flat CSV for complete backward-compatibility
    export_csv_catalog(catalog_data.TOTAL_PRODUCTS_CATALOG, CSV_PATH)


def record_search_query(user_id: Optional[int], query: str, db_path: str = DB_PATH) -> None:
    """Record user search query into search_history (maximum 20 recent per user)."""
    if not query or not query.strip():
        return
    q = query.strip()
    conn = get_db(db_path)
    with conn:
        conn.execute(
            "INSERT INTO search_history (user_id, query) VALUES (?, ?)",
            (user_id, q),
        )
        if user_id:
            # Keep only the last 20 searches for this user
            conn.execute("""
                DELETE FROM search_history
                WHERE id IN (
                    SELECT id FROM search_history
                    WHERE user_id = ?
                    ORDER BY id DESC
                    LIMIT -1 OFFSET 20
                )
            """, (user_id,))
    conn.close()


def record_comparison_event(user_id: Optional[int], product_id: int, product_name: str, db_path: str = DB_PATH) -> None:
    """Record a price comparison event in comparison_history."""
    if not user_id:
        return
    conn = get_db(db_path)
    with conn:
        conn.execute("""
            INSERT INTO comparison_history (user_id, product_id, product_name)
            VALUES (?, ?, ?)
        """, (user_id, product_id, product_name))
        # Keep last 50 comparisons
        conn.execute("""
            DELETE FROM comparison_history
            WHERE id IN (
                SELECT id FROM comparison_history
                WHERE user_id = ?
                ORDER BY id DESC
                LIMIT -1 OFFSET 50
            )
        """, (user_id,))
    conn.close()


def get_user_search_history(user_id: int, limit: int = 10, db_path: str = DB_PATH) -> List[str]:
    """Retrieve distinct recent search queries for a user."""
    conn = get_db(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT query, MAX(created_at) as recent_time
        FROM search_history
        WHERE user_id = ?
        GROUP BY query
        ORDER BY recent_time DESC
        LIMIT ?
    """, (user_id, limit))
    rows = cursor.fetchall()
    conn.close()
    return [r["query"] for r in rows]


def get_user_comparison_history(user_id: int, limit: int = 10, db_path: str = DB_PATH) -> List[Dict[str, Any]]:
    """Retrieve recent comparison events for a user."""
    conn = get_db(db_path)
    cursor = conn.cursor()
    cursor.execute("""
        SELECT c.id, c.product_id, c.product_name, c.timestamp,
               p.brand, p.category, p.local_image, p.rating
        FROM comparison_history c
        LEFT JOIN products p ON c.product_id = p.id
        WHERE c.user_id = ?
        ORDER BY c.timestamp DESC
        LIMIT ?
    """, (user_id, limit))
    rows = cursor.fetchall()
    conn.close()
    return [dict(r) for r in rows]
