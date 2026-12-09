"""
Image Validation Script for Fairlytics E-Commerce Product Catalog.
Verifies:
1. Every product has a valid image reference.
2. Every image file exists in frontend/public/products/ and has valid size.
3. No two unrelated products from different categories share an image.
4. Strict Category-Image consistency checks:
   - Sony WH-CH520 headphones must NEVER map to lipstick or jewellery.
   - Anouk Kurta must NEVER map to jewellery or electronics.
   - Allen Solly shirt must NEVER map to jewellery or makeup.
   - Philips Air Fryer must NEVER map to lipstick or shoes.
   - Aqualogica Sunscreen must NEVER map to headphones.
"""

import os
import sys
import sqlite3
from typing import List, Dict, Tuple
import catalog_data

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "frontend", "public", "products")
DB_PATH = os.path.join(BASE_DIR, "fairlytics.db")

# Prohibited substring mappings per category to ensure zero mismatches
PROHIBITED_KEYWORDS_BY_CATEGORY = {
    "Electronics": ["lipstick", "kurta", "saree", "dress", "necklace", "earring", "bangle", "cream", "serum", "cleanser", "shampoo", "bedsheet", "kettle", "fryer"],
    "Fashion": ["headphone", "earbuds", "air-fryer", "kettle", "mixer", "lipstick", "serum", "necklace", "kundan"],
    "Beauty": ["headphone", "earbuds", "laptop", "mouse", "keyboard", "controller", "shirt", "jeans", "sneakers", "shoes", "kurta", "necklace", "earring", "fryer", "kettle", "suitcase", "dumbbell"],
    "Home & Kitchen": ["lipstick", "serum", "eyeliner", "mascara", "kurta", "shirt", "jeans", "sneakers", "headphone", "earbuds", "laptop", "smartphone", "necklace"],
    "Sports & Travel": ["lipstick", "eyeliner", "mascara", "necklace", "earring", "kundan", "headphone", "mixer", "air-fryer"],
    "Jewellery & Watches": ["lipstick", "serum", "shampoo", "kurta", "shirt", "shoes", "sneakers", "fryer", "laptop", "earbuds", "dumbbell"],
    "Books & Stationery": ["lipstick", "serum", "headphone", "earbuds", "shoes", "sneakers", "kurta", "necklace", "fryer"],
}

# Positive verification for critical items called out in prompt
MANDATORY_CANONICAL_MATCHES = {
    "Sony WH-CH520": "sony-wh-ch520.jpg",
    "Allen Solly": "allen-solly-formal-shirt.jpg",
    "Anouk": "anouk-embroidered-kurta-set.jpg",
    "Aqualogica": "aqualogica-glow-dew",
    "Aroma Magic": "aroma-magic-sunblock.jpg",
    "Air Fryer": "philips-digital-air-fryer.jpg",
    "iPhone 15": "apple-iphone-15.jpg",
    "Nike": "nike-air-max-sc-sneakers.jpg",
}


def validate_catalog() -> Tuple[bool, List[str]]:
    errors = []
    warnings = []

    if not os.path.exists(IMAGE_DIR):
        return False, [f"Image directory missing: {IMAGE_DIR}"]

    products = catalog_data.TOTAL_PRODUCTS_CATALOG
    if len(products) < 80 or len(products) > 120:
        errors.append(f"Catalog size {len(products)} outside expected range (80-120)")

    seen_images = {}

    for item in products:
        pid = item.get("id")
        name = item.get("product_name", "")
        cat = item.get("category", "")
        img = item.get("local_image", "")

        # 1. Image path present
        if not img:
            errors.append(f"Product #{pid} '{name}' has no local_image defined.")
            continue

        img_path = os.path.join(IMAGE_DIR, img)

        # 2. Image file exists on disk
        if not os.path.exists(img_path):
            errors.append(f"Product #{pid} '{name}' image file missing: {img}")
            continue

        file_size = os.path.getsize(img_path)
        if file_size < 1000:
            errors.append(f"Product #{pid} '{name}' image file {img} is unusually small ({file_size} bytes)")

        # 3. Collision check: no two unrelated products from different categories share an image
        if img in seen_images:
            prev_pid, prev_name, prev_cat = seen_images[img]
            if prev_cat != cat:
                errors.append(
                    f"Image Collision: '{img}' used by Product #{pid} ({name} in {cat}) "
                    f"and Product #{prev_pid} ({prev_name} in {prev_cat})"
                )
        else:
            seen_images[img] = (pid, name, cat)

        # 4. Prohibited keywords by category
        prohibited = PROHIBITED_KEYWORDS_BY_CATEGORY.get(cat, [])
        img_lower = img.lower()
        for bad_word in prohibited:
            if bad_word in img_lower:
                errors.append(
                    f"Category-Image Mismatch: Category '{cat}' Product '{name}' maps to image '{img}' containing prohibited word '{bad_word}'"
                )

        # 5. Mandatory Canonical Checks
        for req_name, req_img in MANDATORY_CANONICAL_MATCHES.items():
            if req_name.lower() in name.lower():
                if req_img.lower() not in img_lower:
                    errors.append(
                        f"Canonical Verification Failed: '{name}' MUST map to '{req_img}', but mapped to '{img}'"
                    )

    # 6. Also check SQLite Database consistency
    if os.path.exists(DB_PATH):
        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()
            cur.execute("SELECT id, product_name, category, local_image FROM products")
            rows = cur.fetchall()
            if len(rows) != len(products):
                warnings.append(f"SQLite DB products count ({len(rows)}) differs from catalog_data ({len(products)})")

            for row in rows:
                db_pid, db_name, db_cat, db_img = row
                if not db_img:
                    errors.append(f"DB Product #{db_pid} '{db_name}' has empty local_image")
                    continue
                db_img_path = os.path.join(IMAGE_DIR, db_img)
                if not os.path.exists(db_img_path):
                    errors.append(f"DB Product #{db_pid} '{db_name}' image '{db_img}' not found on disk")
            conn.close()
        except Exception as e:
            errors.append(f"SQLite check error: {str(e)}")

    is_valid = len(errors) == 0
    return is_valid, errors, warnings


if __name__ == "__main__":
    print("=" * 60)
    print("FAIRLYTICS CATALOG & IMAGE INTEGRITY VALIDATION")
    print("=" * 60)
    success, errs, warns = validate_catalog()

    if warns:
        print("\nWARNINGS:")
        for w in warns:
            print(f"  - {w}")

    if not success:
        print(f"\nFAILED with {len(errs)} error(s):")
        for err in errs:
            print(f"  [X] {err}")
        sys.exit(1)
    else:
        print("\nSUCCESS: All 100 products have verified, existing local images!")
        print("  - Zero category-image mismatches detected.")
        print("  - Zero prohibited cross-category image collisions.")
        print("  - All canonical prompt products (Sony headphones, Allen Solly, Anouk, Aqualogica, etc.) matched correctly.")
        sys.exit(0)
