"""
Demo Data Provider for Fairlytics.
Reads from local SQLite catalogue with deterministic simulated marketplace pricing.
Uses the authoritative Fairlytics validation engine for all discount calculations.
"""

import math
import re
from typing import Any, Dict, List, Optional
import database
import engine
from .base_provider import BaseDataProvider


class DemoDataProvider(BaseDataProvider):
    """
    Deterministic local catalogue provider for Fairlytics research and demonstration.
    """

    def __init__(self, db_path: Optional[str] = None):
        self.db_path = db_path or database.DB_PATH

    @property
    def source_mode(self) -> str:
        return "demo"

    @property
    def source_label(self) -> str:
        return "Demo marketplace data"

    def _fetch_all_products_with_listings(self) -> List[Dict[str, Any]]:
        """Fetch all products and their platform listings from SQLite database."""
        conn = database.get_db(self.db_path)
        cursor = conn.cursor()

        cursor.execute("""
            SELECT id, product_name, brand, category, subcategory,
                   description, image_url, local_image, rating, review_count
            FROM products
            ORDER BY id ASC
        """)
        product_rows = cursor.fetchall()

        cursor.execute("""
            SELECT id, product_id, platform, seller, mrp, price,
                   discount_pct, product_url, availability, last_checked, source_type
            FROM platform_listings
            ORDER BY price ASC
        """)
        listing_rows = cursor.fetchall()
        conn.close()

        # Group listings by product_id
        listings_by_prod: Dict[int, List[Dict[str, Any]]] = {}
        for row in listing_rows:
            p_id = row["product_id"]
            if p_id not in listings_by_prod:
                listings_by_prod[p_id] = []
            listings_by_prod[p_id].append(dict(row))

        enriched_products = []
        for p in product_rows:
            prod_dict = dict(p)
            prod_id = prod_dict["id"]
            raw_listings = listings_by_prod.get(prod_id, [])

            # Run through authoritative Fairlytics engine
            evaluation = engine.evaluate_product_listings(raw_listings)

            prod_dict["listings"] = evaluation["all_listings"]
            prod_dict["best_deal"] = evaluation["best_deal"]
            prod_dict["best_genuine_deal"] = evaluation["best_genuine_deal"]
            prod_dict["lowest_price"] = evaluation["lowest_price"]
            prod_dict["genuine_count"] = evaluation["genuine_count"]
            prod_dict["suspicious_count"] = evaluation["suspicious_count"]
            prod_dict["has_genuine_deal"] = evaluation["has_genuine_deal"]
            prod_dict["listings_count"] = len(evaluation["all_listings"])
            prod_dict["platforms"] = list({l["platform"] for l in raw_listings})

            # Convenience fields for cards
            if evaluation["best_deal"]:
                prod_dict["mrp"] = evaluation["best_deal"].get("mrp", 0.0)
                prod_dict["discount_pct"] = evaluation["best_deal"].get("discount_pct", 0.0)
                prod_dict["verdict"] = evaluation["best_deal"].get("verdict", "Suspicious")
                prod_dict["best_platform"] = evaluation["best_deal"].get("platform", "")
                prod_dict["product_url"] = evaluation["best_deal"].get("product_url", "")
            elif raw_listings:
                prod_dict["mrp"] = raw_listings[0].get("mrp", 0.0)
                prod_dict["discount_pct"] = raw_listings[0].get("discount_pct", 0.0)
                prod_dict["verdict"] = "Suspicious"
                prod_dict["best_platform"] = raw_listings[0].get("platform", "")
                prod_dict["product_url"] = raw_listings[0].get("product_url", "")
            else:
                prod_dict["mrp"] = 0.0
                prod_dict["discount_pct"] = 0.0
                prod_dict["verdict"] = "Unknown"
                prod_dict["best_platform"] = ""
                prod_dict["product_url"] = ""

            enriched_products.append(prod_dict)

        return enriched_products

    def search_products(
        self,
        query: str = "",
        filters: Optional[Dict[str, Any]] = None,
        page: int = 1,
        limit: int = 12,
        sort: str = "relevance",
    ) -> Dict[str, Any]:
        """
        Execute product search with comprehensive filtering, sorting, and pagination.
        """
        filters = filters or {}
        all_products = self._fetch_all_products_with_listings()

        # 1. Text Query Filter
        filtered = all_products
        clean_q = (query or "").strip().lower()
        if clean_q:
            tokens = [t for t in re.split(r"\s+", clean_q) if t]

            def matches_query(p: Dict[str, Any]) -> bool:
                searchable_text = f"{p['product_name']} {p['brand']} {p['category']} {p.get('subcategory', '')} {p.get('description', '')}".lower()
                # Check if all tokens match or if full phrase matches
                return clean_q in searchable_text or all(token in searchable_text for token in tokens)

            filtered = [p for p in filtered if matches_query(p)]

        # 2. Category Filter
        cat_filter = (filters.get("category") or "").strip().lower()
        if cat_filter and cat_filter != "all":
            filtered = [
                p for p in filtered
                if p["category"].lower() == cat_filter or p.get("subcategory", "").lower() == cat_filter
            ]

        # 3. Platform Filter
        plat_filter = (filters.get("platform") or "").strip().lower()
        if plat_filter and plat_filter != "all":
            filtered = [
                p for p in filtered
                if any(l["platform"].lower() == plat_filter for l in p.get("listings", []))
            ]

        # 4. Price Range Filter
        min_price = filters.get("min_price")
        if min_price is not None and str(min_price).strip() != "":
            try:
                min_p_val = float(min_price)
                filtered = [p for p in filtered if p.get("lowest_price") is not None and p["lowest_price"] >= min_p_val]
            except (ValueError, TypeError):
                pass

        max_price = filters.get("max_price")
        if max_price is not None and str(max_price).strip() != "":
            try:
                max_p_val = float(max_price)
                filtered = [p for p in filtered if p.get("lowest_price") is not None and p["lowest_price"] <= max_p_val]
            except (ValueError, TypeError):
                pass

        # 5. Discount Percentage Filter
        min_discount = filters.get("min_discount")
        if min_discount is not None and str(min_discount).strip() != "":
            try:
                min_d_val = float(min_discount)
                filtered = [p for p in filtered if p.get("discount_pct", 0.0) >= min_d_val]
            except (ValueError, TypeError):
                pass

        # 6. Verdict Filter ('Genuine' or 'Suspicious')
        verdict_filter = (filters.get("verdict") or "").strip().lower()
        if verdict_filter in ["genuine", "suspicious"]:
            if verdict_filter == "genuine":
                filtered = [p for p in filtered if p.get("has_genuine_deal") is True]
            else:
                filtered = [p for p in filtered if p.get("has_genuine_deal") is False]

        # 7. Sorting
        sort_mode = (sort or "relevance").lower()
        if sort_mode == "price_asc":
            filtered.sort(key=lambda p: (p.get("lowest_price") or 9999999))
        elif sort_mode == "price_desc":
            filtered.sort(key=lambda p: (p.get("lowest_price") or 0), reverse=True)
        elif sort_mode == "discount_desc":
            filtered.sort(key=lambda p: (p.get("discount_pct") or 0), reverse=True)
        elif sort_mode == "best_genuine":
            # Genuine deals first, sorted by lowest price, then non-genuine deals
            filtered.sort(
                key=lambda p: (
                    0 if p.get("has_genuine_deal") else 1,
                    p.get("lowest_price") or 9999999,
                )
            )
        else:
            # Relevance sorting
            if clean_q:
                def relevance_score(p: Dict[str, Any]) -> int:
                    score = 0
                    p_name = p["product_name"].lower()
                    p_brand = p["brand"].lower()
                    if clean_q == p_brand:
                        score += 100
                    if clean_q in p_name:
                        score += 50
                    if clean_q in p_brand:
                        score += 30
                    if p.get("has_genuine_deal"):
                        score += 5
                    return score

                filtered.sort(key=relevance_score, reverse=True)

        # 8. Pagination
        total = len(filtered)
        page = max(1, int(page))
        limit = max(1, min(100, int(limit)))
        total_pages = max(1, math.ceil(total / limit)) if total > 0 else 1
        start_idx = (page - 1) * limit
        end_idx = start_idx + limit
        paginated_products = filtered[start_idx:end_idx]

        return {
            "products": paginated_products,
            "total": total,
            "page": page,
            "limit": limit,
            "total_pages": total_pages,
            "filters_applied": {
                "query": query,
                "category": filters.get("category"),
                "platform": filters.get("platform"),
                "min_price": filters.get("min_price"),
                "max_price": filters.get("max_price"),
                "min_discount": filters.get("min_discount"),
                "verdict": filters.get("verdict"),
                "sort": sort,
            },
            "source_mode": self.source_mode,
            "source_label": self.source_label,
        }

    def get_suggestions(self, query: str, limit: int = 6) -> List[str]:
        """
        Return fast autocomplete suggestions matching the user's query prefix/terms.
        """
        if not query or len(query.strip()) < 1:
            return []

        clean_q = query.strip().lower()
        conn = database.get_db(self.db_path)
        cursor = conn.cursor()

        # Collect matching product names and brand names
        cursor.execute("""
            SELECT DISTINCT product_name FROM products
            WHERE LOWER(product_name) LIKE ?
            LIMIT ?
        """, (f"%{clean_q}%", limit * 2))
        prod_names = [r["product_name"] for r in cursor.fetchall()]

        cursor.execute("""
            SELECT DISTINCT brand FROM products
            WHERE LOWER(brand) LIKE ?
            LIMIT ?
        """, (f"%{clean_q}%", limit))
        brands = [r["brand"] for r in cursor.fetchall()]
        conn.close()

        suggestions = []
        # Put exact prefix matches first
        prefix_matches = [p for p in prod_names if p.lower().startswith(clean_q)]
        other_matches = [p for p in prod_names if not p.lower().startswith(clean_q)]

        for b in brands:
            if b not in suggestions and len(suggestions) < limit:
                suggestions.append(b)

        for p in prefix_matches + other_matches:
            if p not in suggestions and len(suggestions) < limit:
                suggestions.append(p)

        return suggestions[:limit]

    def get_product(self, product_id_or_name: Any) -> Optional[Dict[str, Any]]:
        """
        Retrieve a single product by numeric ID or product name with full evaluated listings.
        """
        conn = database.get_db(self.db_path)
        cursor = conn.cursor()

        is_numeric = False
        try:
            p_id = int(product_id_or_name)
            is_numeric = True
        except (ValueError, TypeError):
            p_id = None

        if is_numeric and p_id is not None:
            cursor.execute("""
                SELECT id, product_name, brand, category, subcategory,
                       description, image_url, local_image, rating, review_count
                FROM products WHERE id = ?
            """, (p_id,))
        else:
            cursor.execute("""
                SELECT id, product_name, brand, category, subcategory,
                       description, image_url, local_image, rating, review_count
                FROM products WHERE LOWER(TRIM(product_name)) = LOWER(TRIM(?))
            """, (str(product_id_or_name),))

        prod_row = cursor.fetchone()
        if not prod_row:
            conn.close()
            return None

        prod_dict = dict(prod_row)
        actual_id = prod_dict["id"]

        cursor.execute("""
            SELECT id, product_id, platform, seller, mrp, price,
                   discount_pct, product_url, availability, last_checked, source_type
            FROM platform_listings
            WHERE product_id = ?
            ORDER BY price ASC
        """, (actual_id,))
        listing_rows = cursor.fetchall()
        conn.close()

        raw_listings = [dict(r) for r in listing_rows]
        evaluation = engine.evaluate_product_listings(raw_listings)

        prod_dict["listings"] = evaluation["all_listings"]
        prod_dict["best_deal"] = evaluation["best_deal"]
        prod_dict["best_genuine_deal"] = evaluation["best_genuine_deal"]
        prod_dict["lowest_price"] = evaluation["lowest_price"]
        prod_dict["genuine_count"] = evaluation["genuine_count"]
        prod_dict["suspicious_count"] = evaluation["suspicious_count"]
        prod_dict["has_genuine_deal"] = evaluation["has_genuine_deal"]
        prod_dict["listings_count"] = len(evaluation["all_listings"])
        prod_dict["source_mode"] = self.source_mode
        prod_dict["source_label"] = self.source_label

        return prod_dict

    def get_platform_listings(self, product_id_or_name: Any) -> List[Dict[str, Any]]:
        """
        Get all validated platform listings for a product.
        """
        prod = self.get_product(product_id_or_name)
        if not prod:
            return []
        return prod.get("listings", [])

    def get_categories(self) -> List[Dict[str, Any]]:
        """
        Get all categories with product counts.
        """
        conn = database.get_db(self.db_path)
        cursor = conn.cursor()
        cursor.execute("""
            SELECT category as name, COUNT(*) as count
            FROM products
            GROUP BY category
            ORDER BY count DESC
        """)
        rows = cursor.fetchall()
        conn.close()
        return [dict(r) for r in rows]

    def get_platforms(self) -> List[str]:
        """
        Get all unique marketplace platforms.
        """
        conn = database.get_db(self.db_path)
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT platform FROM platform_listings ORDER BY platform ASC")
        rows = cursor.fetchall()
        conn.close()
        return [r["platform"] for r in rows]

    def get_catalog_stats(self) -> Dict[str, Any]:
        """
        Compute total products, total listings, genuine counts, and suspicious counts.
        """
        products = self._fetch_all_products_with_listings()
        total_products = len(products)
        total_listings = 0
        total_genuine = 0
        total_suspicious = 0

        for p in products:
            total_listings += p.get("listings_count", 0)
            total_genuine += p.get("genuine_count", 0)
            total_suspicious += p.get("suspicious_count", 0)

        return {
            "total_products": total_products,
            "total_listings": total_listings,
            "genuine_count": total_genuine,
            "suspicious_count": total_suspicious,
            "source_mode": self.source_mode,
            "source_label": self.source_label,
        }
