"""
Dataset generation script for Fairlytics.
Simulates multi-platform pricing with genuine vs artificially inflated MRPs.
Catalog focused on Beauty, Makeup, Skincare, Haircare, Personal Care, and exactly 2 Jewellery items.
"""

import csv
import os

PRODUCTS_CATALOG = [
    # -------------------------------------------------------------
    # 1. INITIAL FEATURED PRODUCTS (4 items)
    # -------------------------------------------------------------
    {
        "product_name": "Maybelline New York Super Stay Matte Ink Liquid Lipstick",
        "category": "Makeup",
        "brand": "Maybelline New York",
        "image": "maybelline-superstay-matte-ink.jpg",
        "rating": 4.5,
        "description": "Up to 16-hour saturated liquid matte finish with precision arrow applicator.",
        "is_featured": True,
        "listings": [
            {"platform": "Amazon", "price": 374.0, "mrp": 650.0},
            {"platform": "Nykaa", "price": 399.0, "mrp": 650.0},
            {"platform": "Myntra", "price": 389.0, "mrp": 650.0},
            {"platform": "Flipkart", "price": 410.0, "mrp": 899.0}, # Suspicious inflated MRP
            {"platform": "Tira", "price": 425.0, "mrp": 650.0},
        ],
    },
    {
        "product_name": "Lakmé 9 to 5 Primer + Matte Lip Color",
        "category": "Makeup",
        "brand": "Lakmé",
        "image": "lakme-9to5-matte-lip-color.jpg",
        "rating": 4.3,
        "description": "Built-in primer with intense matte color payoff for smooth, crease-free wear.",
        "is_featured": True,
        "listings": [
            {"platform": "Amazon", "price": 599.0, "mrp": 650.0},
            {"platform": "Nykaa", "price": 615.0, "mrp": 650.0},
            {"platform": "Purplle", "price": 589.0, "mrp": 650.0},
            {"platform": "Flipkart", "price": 620.0, "mrp": 1199.0}, # Suspicious inflated MRP
            {"platform": "Ajio", "price": 630.0, "mrp": 650.0},
        ],
    },
    {
        "product_name": "Sukkhi Women's Gold Plated Necklace Set",
        "category": "Jewellery",
        "brand": "Sukkhi",
        "image": "sukkhi-gold-necklace.jpg",
        "rating": 4.1,
        "description": "Traditional gold-plated Australian diamond necklace with matching jhumki earrings.",
        "is_featured": True,
        "listings": [
            {"platform": "Amazon", "price": 284.0, "mrp": 999.0}, # Suspicious inflated MRP (71.6% off, 3.5x)
            {"platform": "Flipkart", "price": 299.0, "mrp": 1299.0}, # Suspicious inflated MRP
            {"platform": "Meesho", "price": 275.0, "mrp": 899.0}, # Suspicious inflated MRP
            {"platform": "Myntra", "price": 349.0, "mrp": 1499.0}, # Suspicious inflated MRP
        ],
    },
    {
        "product_name": "Zaveri Pearls Kundan Choker Necklace Set",
        "category": "Jewellery",
        "brand": "Zaveri Pearls",
        "image": "zaveri-kundan-set.jpg",
        "rating": 4.4,
        "description": "Antique gold-toned green Kundan bridal choker necklace set with cluster pearls.",
        "is_featured": True,
        "listings": [
            {"platform": "Amazon", "price": 379.0, "mrp": 2995.0}, # Suspicious inflated MRP (87.3% off, 7.9x)
            {"platform": "Myntra", "price": 419.0, "mrp": 2895.0}, # Suspicious inflated MRP
            {"platform": "Nykaa", "price": 449.0, "mrp": 2995.0}, # Suspicious inflated MRP
            {"platform": "Flipkart", "price": 399.0, "mrp": 2995.0}, # Suspicious inflated MRP
        ],
    },

    # -------------------------------------------------------------
    # 2. ADDITIONAL BEAUTY / PERSONAL CARE PRODUCTS (16 items)
    # -------------------------------------------------------------
    {
        "product_name": "Minimalist 10% Vitamin C Brightening Face Serum",
        "category": "Skincare",
        "brand": "Minimalist",
        "image": "vitamin-c-serum.svg",
        "rating": 4.6,
        "description": "Formulated with Centella water to reduce dullness, dark spots, and oxidative damage.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 664.0, "mrp": 699.0},
            {"platform": "Nykaa", "price": 679.0, "mrp": 699.0},
            {"platform": "Purplle", "price": 664.0, "mrp": 699.0},
            {"platform": "Tira", "price": 699.0, "mrp": 699.0},
            {"platform": "Flipkart", "price": 650.0, "mrp": 1299.0}, # Suspicious
        ],
    },
    {
        "product_name": "L'Oreal Paris Revitalift Hyaluronic Acid Serum",
        "category": "Skincare",
        "brand": "L'Oreal Paris",
        "image": "hyaluronic-acid-serum.svg",
        "rating": 4.5,
        "description": "1.5% pure hyaluronic acid for micro-plumped, deeply hydrated, youthful skin.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 749.0, "mrp": 999.0},
            {"platform": "Nykaa", "price": 799.0, "mrp": 999.0},
            {"platform": "Myntra", "price": 779.0, "mrp": 999.0},
            {"platform": "Tira", "price": 799.0, "mrp": 999.0},
            {"platform": "Meesho", "price": 699.0, "mrp": 1799.0}, # Suspicious
        ],
    },
    {
        "product_name": "The Ordinary Niacinamide 10% + Zinc 1% Face Serum",
        "category": "Skincare",
        "brand": "The Ordinary",
        "image": "niacinamide-serum.svg",
        "rating": 4.7,
        "description": "High-strength vitamin and mineral blemish formula to refine skin texture.",
        "is_featured": False,
        "listings": [
            {"platform": "Nykaa", "price": 570.0, "mrp": 600.0},
            {"platform": "Sephora", "price": 600.0, "mrp": 600.0},
            {"platform": "Tira", "price": 585.0, "mrp": 600.0},
            {"platform": "Amazon", "price": 570.0, "mrp": 600.0},
        ],
    },
    {
        "product_name": "Derma Co 1% Hyaluronic Sunscreen Aqua Gel SPF 50",
        "category": "Skincare",
        "brand": "The Derma Co",
        "image": "spf-50-sunscreen.svg",
        "rating": 4.4,
        "description": "Non-greasy, fragrance-free broad spectrum protection against UVA/UVB rays and blue light.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 449.0, "mrp": 499.0},
            {"platform": "Nykaa", "price": 465.0, "mrp": 499.0},
            {"platform": "Purplle", "price": 439.0, "mrp": 499.0},
            {"platform": "Flipkart", "price": 440.0, "mrp": 999.0}, # Suspicious
        ],
    },
    {
        "product_name": "Cetaphil Gentle Foaming Daily Facial Cleanser",
        "category": "Skincare",
        "brand": "Cetaphil",
        "image": "gentle-foaming-cleanser.svg",
        "rating": 4.6,
        "description": "Dermatologist-recommended self-foaming pump cleanser for sensitive and normal skin.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 499.0, "mrp": 575.0},
            {"platform": "Nykaa", "price": 515.0, "mrp": 575.0},
            {"platform": "NewU", "price": 545.0, "mrp": 575.0},
            {"platform": "Purplle", "price": 510.0, "mrp": 575.0},
        ],
    },
    {
        "product_name": "Maybelline Fit Me Matte + Poreless Liquid Foundation",
        "category": "Makeup",
        "brand": "Maybelline New York",
        "image": "fit-me-foundation.svg",
        "rating": 4.4,
        "description": "Natural seamless coverage that refines pores and leaves a breathable natural matte finish.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 479.0, "mrp": 629.0},
            {"platform": "Nykaa", "price": 499.0, "mrp": 629.0},
            {"platform": "Myntra", "price": 489.0, "mrp": 629.0},
            {"platform": "Flipkart", "price": 510.0, "mrp": 1099.0}, # Suspicious
            {"platform": "SUGAR Cosmetics", "price": 549.0, "mrp": 629.0},
        ],
    },
    {
        "product_name": "L'Oreal Paris Voluminous Lash Paradise Waterproof Mascara",
        "category": "Makeup",
        "brand": "L'Oreal Paris",
        "image": "waterproof-mascara.svg",
        "rating": 4.5,
        "description": "Feathery soft full lash volume with 200+ supple bristles and all-day smudge resistance.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 629.0, "mrp": 899.0},
            {"platform": "Nykaa", "price": 699.0, "mrp": 899.0},
            {"platform": "Myntra", "price": 649.0, "mrp": 899.0},
            {"platform": "Tira", "price": 719.0, "mrp": 899.0},
        ],
    },
    {
        "product_name": "Plum Eye-Stay-Confident Waterproof Liquid Eyeliner",
        "category": "Makeup",
        "brand": "Plum",
        "image": "liquid-eyeliner.svg",
        "rating": 4.3,
        "description": "Ultra-matte intense black finish with precision felt-tip applicator for sharp wings.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 395.0, "mrp": 495.0},
            {"platform": "Nykaa", "price": 415.0, "mrp": 495.0},
            {"platform": "Purplle", "price": 385.0, "mrp": 495.0},
            {"platform": "Smytten", "price": 420.0, "mrp": 495.0},
        ],
    },
    {
        "product_name": "Swiss Beauty Ultimate 9-Color Nude Eyeshadow Palette",
        "category": "Makeup",
        "brand": "Swiss Beauty",
        "image": "eyeshadow-palette.svg",
        "rating": 4.2,
        "description": "Velvety smooth blendable matte and metallic shimmer shades for versatile eye looks.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 249.0, "mrp": 349.0},
            {"platform": "Nykaa", "price": 279.0, "mrp": 349.0},
            {"platform": "Purplle", "price": 245.0, "mrp": 349.0},
            {"platform": "Meesho", "price": 219.0, "mrp": 799.0}, # Suspicious
        ],
    },
    {
        "product_name": "Kay Beauty Matte HD Cream Blush",
        "category": "Makeup",
        "brand": "Kay Beauty",
        "image": "cream-blush.svg",
        "rating": 4.6,
        "description": "Mousse-to-powder weightless cream blush enriched with avocado and marula oil.",
        "is_featured": False,
        "listings": [
            {"platform": "Nykaa", "price": 699.0, "mrp": 799.0},
            {"platform": "Amazon", "price": 719.0, "mrp": 799.0},
            {"platform": "Tira", "price": 749.0, "mrp": 799.0},
        ],
    },
    {
        "product_name": "Sebamed Lip Defense Stick with SPF 30",
        "category": "Personal Care",
        "brand": "Sebamed",
        "image": "lip-balm-spf.svg",
        "rating": 4.5,
        "description": "Intensive lip care balm with jojoba oil, vitamin E, and UV protection filters.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 399.0, "mrp": 450.0},
            {"platform": "Nykaa", "price": 420.0, "mrp": 450.0},
            {"platform": "NewU", "price": 435.0, "mrp": 450.0},
            {"platform": "Purplle", "price": 410.0, "mrp": 450.0},
        ],
    },
    {
        "product_name": "Scalpe Pro Anti-Dandruff Daily Hair Shampoo",
        "category": "Haircare",
        "brand": "Scalpe Pro",
        "image": "anti-dandruff-shampoo.svg",
        "rating": 4.4,
        "description": "Climbazole and ZPTO 3-way action formula that eliminates dandruff and relieves itching.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 349.0, "mrp": 390.0},
            {"platform": "Flipkart", "price": 355.0, "mrp": 390.0},
            {"platform": "Nykaa", "price": 365.0, "mrp": 390.0},
            {"platform": "Purplle", "price": 340.0, "mrp": 390.0},
        ],
    },
    {
        "product_name": "Streax Professional Vitariche Gloss Keratin Hair Serum",
        "category": "Haircare",
        "brand": "Streax Professional",
        "image": "keratin-hair-serum.svg",
        "rating": 4.3,
        "description": "Macadamia oil and vitamin E infused hair gloss serum for frizz-free silkiness.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 235.0, "mrp": 275.0},
            {"platform": "Nykaa", "price": 249.0, "mrp": 275.0},
            {"platform": "Purplle", "price": 230.0, "mrp": 275.0},
            {"platform": "Flipkart", "price": 240.0, "mrp": 699.0}, # Suspicious
        ],
    },
    {
        "product_name": "Mamaearth Argan & Keratin Deep Repair Hair Mask",
        "category": "Haircare",
        "brand": "Mamaearth",
        "image": "nourishing-hair-mask.svg",
        "rating": 4.2,
        "description": "Deep conditioning treatment with milk protein and tea tree oil to heal damaged strands.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 529.0, "mrp": 599.0},
            {"platform": "Nykaa", "price": 549.0, "mrp": 599.0},
            {"platform": "Purplle", "price": 519.0, "mrp": 599.0},
            {"platform": "Ajio", "price": 559.0, "mrp": 599.0},
        ],
    },
    {
        "product_name": "Dot & Key Ceramides & Hyaluronic Skin Barrier Moisturizer",
        "category": "Skincare",
        "brand": "Dot & Key",
        "image": "ceramides-moisturizer.svg",
        "rating": 4.5,
        "description": "Infused with 5 essential ceramides and probiotics to strengthen damaged moisture barriers.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 355.0, "mrp": 395.0},
            {"platform": "Nykaa", "price": 375.0, "mrp": 395.0},
            {"platform": "Maccaron", "price": 360.0, "mrp": 395.0},
            {"platform": "Purplle", "price": 350.0, "mrp": 395.0},
        ],
    },
    {
        "product_name": "Garnier Skin Naturals Micellar Cleansing Water",
        "category": "Skincare",
        "brand": "Garnier",
        "image": "micellar-cleansing-water.svg",
        "rating": 4.5,
        "description": "All-in-1 micelle technology lifts makeup, dirt, and excess sebum without harsh rubbing.",
        "is_featured": False,
        "listings": [
            {"platform": "Amazon", "price": 269.0, "mrp": 349.0},
            {"platform": "Nykaa", "price": 289.0, "mrp": 349.0},
            {"platform": "Purplle", "price": 260.0, "mrp": 349.0},
            {"platform": "Myntra", "price": 295.0, "mrp": 349.0},
        ],
    },
]


def generate_dataset(output_path="data/products.csv"):
    rows = []

    for item in PRODUCTS_CATALOG:
        for list_item in item["listings"]:
            mrp = float(list_item["mrp"])
            price = float(list_item["price"])
            discount_pct = round(((mrp - price) / mrp) * 100.0, 2) if mrp > 0 and price <= mrp else 0.0

            rows.append({
                "product_name": item["product_name"],
                "category": item["category"],
                "brand": item["brand"],
                "image": item["image"],
                "rating": item["rating"],
                "description": item["description"],
                "is_featured": "1" if item["is_featured"] else "0",
                "platform": list_item["platform"],
                "mrp": mrp,
                "price": price,
                "discount_pct": discount_pct,
                "product_url": f"https://www.amazon.in/s?k={item['product_name'].replace(' ', '+')}",
            })

    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    fieldnames = [
        "product_name",
        "category",
        "brand",
        "image",
        "rating",
        "description",
        "is_featured",
        "platform",
        "mrp",
        "price",
        "discount_pct",
        "product_url",
    ]

    with open(output_path, mode="w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    print(f"Generated {len(rows)} product listings across {len(PRODUCTS_CATALOG)} products into '{output_path}'.")
    return output_path


if __name__ == "__main__":
    generate_dataset()
