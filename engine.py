"""
Fairlytics Core Engine.
Handles dataset loading, preprocessing, discount authenticity validation,
price comparison across platforms, and best deal calculation.
NO Flask dependencies.
"""

import os
from typing import Any, Dict, List, Optional
import pandas as pd

# Constants for discount authenticity validation
SUSPICIOUS_DISCOUNT_THRESHOLD = 45.0
MAX_REALISTIC_MRP_MULTIPLE = 1.8


def preprocess(df: pd.DataFrame) -> pd.DataFrame:
    """
    Clean and preprocess the raw products dataset:
    - Drop nulls on key columns
    - Strip text whitespace
    - Coerce mrp and price to numeric
    - Drop duplicates on product_name and platform
    - Recompute discount_pct from mrp and price
    - Reset index
    """
    if df is None or df.empty:
        return pd.DataFrame(
            columns=["product_name", "category", "platform", "mrp", "price", "discount_pct"]
        )

    df = df.copy()
    key_cols = ["product_name", "category", "platform", "mrp", "price"]
    available_keys = [c for c in key_cols if c in df.columns]
    df = df.dropna(subset=available_keys)

    # Strip text fields
    for text_col in ["product_name", "category", "platform"]:
        if text_col in df.columns:
            df[text_col] = df[text_col].astype(str).str.strip()

    # Coerce numeric values
    df["mrp"] = pd.to_numeric(df["mrp"], errors="coerce")
    df["price"] = pd.to_numeric(df["price"], errors="coerce")
    df = df.dropna(subset=["mrp", "price"])

    # Drop duplicate listings for the same product on the same platform
    df = df.drop_duplicates(subset=["product_name", "platform"])

    # Recompute discount percentage
    def _calc_discount(row):
        m = row["mrp"]
        p = row["price"]
        if m > 0 and p <= m:
            return round(((m - p) / m) * 100.0, 2)
        return 0.0

    df["discount_pct"] = df.apply(_calc_discount, axis=1)
    df = df.reset_index(drop=True)
    return df


def load_dataset(path: str = "data/products.csv") -> pd.DataFrame:
    """
    Load dataset from CSV file path and preprocess it.
    """
    if not os.path.exists(path):
        raise FileNotFoundError(
            f"Dataset not found at '{path}'. Run generate_dataset.py first."
        )
    df = pd.read_csv(path)
    return preprocess(df)


def validate_discount(mrp: float, price: float) -> Dict[str, Any]:
    """
    Validate whether a discount is Genuine or Suspicious (fake / inflated MRP).
    Handles edge cases (price<=0, mrp<=0, price>mrp) defensively.
    """
    try:
        mrp_val = float(mrp)
        price_val = float(price)
    except (ValueError, TypeError):
        return {
            "verdict": "Suspicious",
            "discount_pct": 0.0,
            "mrp_multiple": 0.0,
            "reason": "Invalid non-numeric MRP or price value.",
        }

    if price_val <= 0 or mrp_val <= 0:
        return {
            "verdict": "Suspicious",
            "discount_pct": 0.0,
            "mrp_multiple": 0.0,
            "reason": "Price or MRP is zero or negative.",
        }

    if price_val > mrp_val:
        mrp_mult = round(mrp_val / price_val, 2)
        return {
            "verdict": "Suspicious",
            "discount_pct": 0.0,
            "mrp_multiple": mrp_mult,
            "reason": "Selling price exceeds listed MRP.",
        }

    discount_pct = round(((mrp_val - price_val) / mrp_val) * 100.0, 2)
    mrp_multiple = round(mrp_val / price_val, 2)

    is_high_discount = discount_pct >= SUSPICIOUS_DISCOUNT_THRESHOLD
    is_high_multiple = mrp_multiple >= MAX_REALISTIC_MRP_MULTIPLE

    if is_high_discount or is_high_multiple:
        verdict = "Suspicious"
        if is_high_discount and is_high_multiple:
            reason = (
                f"Suspiciously high discount ({discount_pct:.1f}%) with inflated MRP "
                f"({mrp_multiple:.2f}x of selling price)."
            )
        elif is_high_discount:
            reason = (
                f"Discount of {discount_pct:.1f}% exceeds authentic threshold "
                f"({SUSPICIOUS_DISCOUNT_THRESHOLD:.1f}%)."
            )
        else:
            reason = (
                f"MRP multiple of {mrp_multiple:.2f}x exceeds realistic limit "
                f"({MAX_REALISTIC_MRP_MULTIPLE:.1f}x)."
            )
    else:
        verdict = "Genuine"
        reason = (
            f"Authentic pricing: reasonable discount ({discount_pct:.1f}%) and "
            f"realistic MRP multiple ({mrp_multiple:.2f}x)."
        )

    return {
        "verdict": verdict,
        "discount_pct": discount_pct,
        "mrp_multiple": mrp_multiple,
        "reason": reason,
    }


def compare_prices(df: pd.DataFrame, product_name: str) -> List[Dict[str, Any]]:
    """
    Compare prices for a product across platforms, annotated with validation output,
    sorted by price ascending.
    """
    if df is None or df.empty or not product_name:
        return []

    target_name = str(product_name).strip().lower()
    matched_df = df[df["product_name"].astype(str).str.strip().str.lower() == target_name].copy()
    if matched_df.empty:
        return []

    matched_df = matched_df.sort_values(by="price", ascending=True)

    results = []
    for _, row in matched_df.iterrows():
        val = validate_discount(row["mrp"], row["price"])
        item = {
            "product_name": row["product_name"],
            "category": row["category"],
            "brand": str(row.get("brand", "")).strip() if "brand" in row and pd.notna(row["brand"]) else "",
            "image": str(row.get("image", "")).strip() if "image" in row and pd.notna(row["image"]) else "",
            "rating": float(row.get("rating", 4.5)) if "rating" in row and pd.notna(row["rating"]) else 4.5,
            "description": str(row.get("description", "")).strip() if "description" in row and pd.notna(row["description"]) else "",
            "product_url": str(row.get("product_url", "")).strip() if "product_url" in row and pd.notna(row["product_url"]) else "",
            "platform": row["platform"],
            "mrp": float(row["mrp"]),
            "price": float(row["price"]),
            "discount_pct": val["discount_pct"],
            "verdict": val["verdict"],
            "mrp_multiple": val["mrp_multiple"],
            "reason": val["reason"],
        }
        results.append(item)

    return results


def best_deal(results: List[Dict[str, Any]]) -> Optional[Dict[str, Any]]:
    """
    Calculate the best deal from comparison results.
    Picks the lowest price among Genuine listings.
    If none are Genuine, falls back to the lowest overall price with a warning note.
    """
    if not results:
        return None

    genuine_listings = [r for r in results if r.get("verdict") == "Genuine"]

    if genuine_listings:
        best = min(genuine_listings, key=lambda x: x["price"]).copy()
        best["note"] = None
        return best
    else:
        best = min(results, key=lambda x: x["price"]).copy()
        best["note"] = (
            "Warning: No genuine discounts found for this product. "
            "Showing lowest overall price with unverified/inflated discount."
        )
        return best


def list_products(df: pd.DataFrame) -> List[str]:
    """
    Return a sorted list of unique product names from the dataframe.
    """
    if df is None or df.empty:
        return []
    return sorted(df["product_name"].dropna().astype(str).str.strip().unique().tolist())


def evaluate_product_listings(listings: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Evaluate and validate all platform listings for a product following Fairlytics rules:
    1. Validates every listing using validate_discount
    2. Separates Genuine and Suspicious listings
    3. Identifies the lowest price listing overall
    4. Identifies the best genuine deal (lowest price among Genuine listings)
    5. Sets best_deal:
       - Lowest price Genuine listing if one exists (is_genuine_deal=True)
       - If none are Genuine, lowest overall price marked:
         'Lowest Price — Not Verified Genuine' (is_genuine_deal=False)
    """
    if not listings:
        return {
            "best_deal": None,
            "lowest_price": None,
            "best_genuine_deal": None,
            "all_listings": [],
            "genuine_count": 0,
            "suspicious_count": 0,
            "has_genuine_deal": False,
        }

    validated_listings = []
    for item in listings:
        row = dict(item)
        val = validate_discount(row.get("mrp", 0.0), row.get("price", 0.0))
        row["discount_pct"] = val["discount_pct"]
        row["mrp_multiple"] = val["mrp_multiple"]
        row["verdict"] = val["verdict"]
        row["reason"] = val["reason"]
        validated_listings.append(row)

    # Sort listings by price ascending
    validated_listings.sort(key=lambda x: float(x.get("price", 0.0)))

    genuine_listings = [r for r in validated_listings if r.get("verdict") == "Genuine"]
    suspicious_listings = [r for r in validated_listings if r.get("verdict") == "Suspicious"]

    lowest_listing = validated_listings[0]
    lowest_price = float(lowest_listing.get("price", 0.0))

    if genuine_listings:
        best_genuine_deal = genuine_listings[0].copy()
        best_deal_item = best_genuine_deal.copy()
        best_deal_item["badge_label"] = "Best Genuine Deal"
        best_deal_item["is_genuine_deal"] = True
        best_deal_item["note"] = None
        has_genuine = True
    else:
        best_genuine_deal = None
        best_deal_item = lowest_listing.copy()
        best_deal_item["badge_label"] = "Lowest Price — Not Verified Genuine"
        best_deal_item["is_genuine_deal"] = False
        best_deal_item["note"] = (
            "Warning: No genuine discounts found for this product. "
            "Showing lowest overall price with unverified/inflated discount."
        )
        has_genuine = False

    return {
        "best_deal": best_deal_item,
        "lowest_price": lowest_price,
        "best_genuine_deal": best_genuine_deal,
        "all_listings": validated_listings,
        "genuine_count": len(genuine_listings),
        "suspicious_count": len(suspicious_listings),
        "has_genuine_deal": has_genuine,
    }

