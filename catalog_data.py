"""
Deterministic General E-Commerce Product Catalog for Fairlytics.
Contains 100 realistic products with dedicated authentic local studio images.
Natural category distribution:
- Electronics / Phones / Audio / Gaming: 29 products
- Fashion / Footwear / Bags: 18 products
- Beauty / Skincare / Haircare: 16 products
- Home & Kitchen: 16 products
- Sports & Travel: 10 products
- Jewellery & Watches: 6 products
- Books & Stationery: 5 products
"""

from typing import Any, Dict, List

CATEGORIES_DATA = [
    {"name": "Electronics", "slug": "electronics"},
    {"name": "Fashion", "slug": "fashion"},
    {"name": "Beauty", "slug": "beauty"},
    {"name": "Home & Kitchen", "slug": "home-kitchen"},
    {"name": "Sports & Travel", "slug": "sports-travel"},
    {"name": "Jewellery & Watches", "slug": "jewellery-watches"},
    {"name": "Books & Stationery", "slug": "books-stationery"},
]

PLATFORMS_LIST = [
    "Amazon", "Flipkart", "Myntra", "Nykaa", "Croma",
    "Reliance Digital", "Ajio", "Meesho", "Tata CLiQ"
]

TOTAL_PRODUCTS_CATALOG: List[Dict[str, Any]] = [
    # =========================================================================
    # 1. ELECTRONICS / PHONES / LAPTOPS / AUDIO / GAMING (29 Products)
    # =========================================================================
    {
        "id": 1,
        "product_name": "Sony WH-CH520 Wireless Bluetooth On-Ear Headphones",
        "brand": "Sony",
        "category": "Electronics",
        "subcategory": "Audio",
        "description": "Up to 50 hours battery life with quick charge, multipoint connection, and DSEE audio upscaling.",
        "rating": 4.5,
        "review_count": 8900,
        "local_image": "sony-wh-ch520.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 4990.0, "price": 3800.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 4990.0, "price": 3999.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 4990.0, "price": 3890.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 4990.0, "price": 4190.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "GadgetDeals India", "mrp": 8990.0, "price": 3650.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 2,
        "product_name": "boAt Rockerz 450 Bluetooth On-Ear Headphones",
        "brand": "boAt",
        "category": "Electronics",
        "subcategory": "Audio",
        "description": "40mm dynamic drivers with up to 15 hours playback, padded earcups, and dual connectivity.",
        "rating": 4.2,
        "review_count": 34100,
        "local_image": "boat-rockerz-450.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 3990.0, "price": 1299.0, "availability": "In Stock"}, # Suspicious 67% off
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 3990.0, "price": 1399.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1999.0, "price": 1349.0, "availability": "In Stock"}, # Genuine baseline
            {"platform": "Meesho", "seller": "AudioKing", "mrp": 4990.0, "price": 1199.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 3,
        "product_name": "JBL Tune 510BT Wireless On-Ear Headphones",
        "brand": "JBL",
        "category": "Electronics",
        "subcategory": "Audio",
        "description": "Renowned JBL Pure Bass sound with Bluetooth 5.0 and up to 40 hours battery life with USB-C.",
        "rating": 4.4,
        "review_count": 14200,
        "local_image": "jbl-tune-510bt.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 4499.0, "price": 2799.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 4499.0, "price": 2899.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 4499.0, "price": 2999.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 4499.0, "price": 2849.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "DiscountAudio", "mrp": 7999.0, "price": 2650.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 4,
        "product_name": "Apple AirPods Pro (2nd Generation) with MagSafe Case (USB-C)",
        "brand": "Apple",
        "category": "Electronics",
        "subcategory": "Audio",
        "description": "Up to 2x more Active Noise Cancellation, Transparency mode, and Adaptive Audio with H2 chip.",
        "rating": 4.8,
        "review_count": 18500,
        "local_image": "apple-airpods-pro-2.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 24900.0, "price": 20999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 24900.0, "price": 21499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 24900.0, "price": 21990.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 24900.0, "price": 22490.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "GlobalImports", "mrp": 39999.0, "price": 18500.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 5,
        "product_name": "Samsung Galaxy Buds 2 Pro Wireless Noise Cancelling Earbuds",
        "brand": "Samsung",
        "category": "Electronics",
        "subcategory": "Audio",
        "description": "24-bit Hi-Fi audio with enhanced 360 Audio and intelligent active noise cancellation.",
        "rating": 4.5,
        "review_count": 7800,
        "local_image": "samsung-galaxy-buds-2-pro.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 19999.0, "price": 9999.0, "availability": "In Stock"}, # Suspicious 50% off
            {"platform": "Samsung", "seller": "Samsung Direct", "mrp": 14999.0, "price": 10499.0, "availability": "In Stock"}, # Genuine baseline
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 19999.0, "price": 10299.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 14999.0, "price": 10990.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 6,
        "product_name": "Sony SRS-XB13 Extra Bass Portable Wireless Speaker",
        "brand": "Sony",
        "category": "Electronics",
        "subcategory": "Audio",
        "description": "Compact IP67 water and dustproof speaker with Sound Diffusion Processor and 16-hour battery.",
        "rating": 4.6,
        "review_count": 6700,
        "local_image": "sony-srs-xb13.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 4990.0, "price": 3490.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 4990.0, "price": 3699.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 4990.0, "price": 3590.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 4990.0, "price": 3790.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 7,
        "product_name": "JBL Flip 6 Portable Waterproof Bluetooth Speaker",
        "brand": "JBL",
        "category": "Electronics",
        "subcategory": "Audio",
        "description": "Bold 2-way speaker system delivering powerful, crystal-clear sound with IP67 waterproof protection.",
        "rating": 4.7,
        "review_count": 9200,
        "local_image": "jbl-flip-6.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 13999.0, "price": 9999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 13999.0, "price": 10499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 13999.0, "price": 10190.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "BazaarElectronics", "mrp": 19999.0, "price": 8990.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 8,
        "product_name": "HyperX Cloud Stinger 2 Gaming Headset for PC",
        "brand": "HyperX",
        "category": "Electronics",
        "subcategory": "Gaming",
        "description": "Lightweight 275g comfort headset with 50mm directional drivers and swivel-to-mute microphone.",
        "rating": 4.4,
        "review_count": 5100,
        "local_image": "hyperx-cloud-stinger-2.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cloudtail India", "mrp": 4690.0, "price": 3490.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 4690.0, "price": 3699.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 4690.0, "price": 3590.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 9,
        "product_name": "Apple iPhone 15 (128 GB) - Black",
        "brand": "Apple",
        "category": "Electronics",
        "subcategory": "Phones",
        "description": "Dynamic Island, 48MP main camera with 2x Telephoto, A16 Bionic chip, and USB-C connectivity.",
        "rating": 4.7,
        "review_count": 24800,
        "local_image": "apple-iphone-15.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 79600.0, "price": 69999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 79600.0, "price": 70499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 79600.0, "price": 71990.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 79600.0, "price": 72490.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "ImportMobiles", "mrp": 99999.0, "price": 64999.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 10,
        "product_name": "Samsung Galaxy S24 5G Smartphone (8GB RAM, 128GB)",
        "brand": "Samsung",
        "category": "Electronics",
        "subcategory": "Phones",
        "description": "Galaxy AI phone with 6.2-inch Dynamic AMOLED 2X 120Hz display and 50MP pro-grade camera.",
        "rating": 4.6,
        "review_count": 11300,
        "local_image": "samsung-galaxy-s24.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 74999.0, "price": 64999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 74999.0, "price": 65499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 74999.0, "price": 66990.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 74999.0, "price": 66490.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 11,
        "product_name": "OnePlus 12R 5G (Cool Blue, 16GB RAM, 256GB)",
        "brand": "OnePlus",
        "category": "Electronics",
        "subcategory": "Phones",
        "description": "Snapdragon 8 Gen 2 processor with 120Hz ProXDR display and 100W SUPERVOOC fast charging.",
        "rating": 4.5,
        "review_count": 16400,
        "local_image": "oneplus-12r.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 45999.0, "price": 42999.0, "availability": "In Stock"},
            {"platform": "OnePlus", "seller": "OnePlus Direct", "mrp": 45999.0, "price": 43499.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 45999.0, "price": 43999.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 45999.0, "price": 43990.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 12,
        "product_name": "Google Pixel 8 5G (Obsidian, 128GB)",
        "brand": "Google",
        "category": "Electronics",
        "subcategory": "Phones",
        "description": "Google Tensor G3 chip, best-in-class computational photography with Best Take, and 7 years of OS updates.",
        "rating": 4.5,
        "review_count": 7900,
        "local_image": "google-pixel-8.jpg",
        "listings": [
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 75999.0, "price": 59999.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "ImportElectronics", "mrp": 75999.0, "price": 62499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 75999.0, "price": 63990.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 13,
        "product_name": "Redmi Note 13 Pro 5G (Midnight Black, 128GB)",
        "brand": "Xiaomi",
        "category": "Electronics",
        "subcategory": "Phones",
        "description": "200MP OIS ultra-clear camera with 1.5K 120Hz AMOLED display and 67W Turbo Charge.",
        "rating": 4.3,
        "review_count": 18200,
        "local_image": "redmi-note-13-pro.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 28999.0, "price": 24999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 28999.0, "price": 25499.0, "availability": "In Stock"},
            {"platform": "Mi Store", "seller": "Xiaomi Direct", "mrp": 28999.0, "price": 24999.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "MobileZone", "mrp": 42999.0, "price": 23900.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 14,
        "product_name": "realme 12 Pro+ 5G (Submarine Blue, 256GB)",
        "brand": "realme",
        "category": "Electronics",
        "subcategory": "Phones",
        "description": "Periscope portrait camera with luxury watch design by Ollivier Savéo and 120Hz curved display.",
        "rating": 4.4,
        "review_count": 9400,
        "local_image": "realme-12-pro-plus.jpg",
        "listings": [
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 34999.0, "price": 29999.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "RetailStar", "mrp": 34999.0, "price": 30499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 34999.0, "price": 30990.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 15,
        "product_name": "HP Pavilion 15 (13th Gen Intel Core i5, 16GB RAM, 512GB SSD)",
        "brand": "HP",
        "category": "Electronics",
        "subcategory": "Laptops",
        "description": "15.6-inch FHD micro-edge display with Intel Iris Xe Graphics, backlit keyboard, and Windows 11.",
        "rating": 4.4,
        "review_count": 4800,
        "local_image": "hp-pavilion-15.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 78900.0, "price": 63990.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 78900.0, "price": 64990.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 78900.0, "price": 65490.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 78900.0, "price": 66990.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 16,
        "product_name": "Lenovo IdeaPad Slim 3 (Intel Core i5 12th Gen, 16GB, 512GB SSD)",
        "brand": "Lenovo",
        "category": "Electronics",
        "subcategory": "Laptops",
        "description": "Ultra-slim 15.6-inch laptop with Dolby Audio, privacy shutter webcam, and rapid charge battery.",
        "rating": 4.3,
        "review_count": 6200,
        "local_image": "lenovo-ideapad-slim-3.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 69990.0, "price": 51990.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 69990.0, "price": 52990.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 69990.0, "price": 53490.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 69990.0, "price": 54490.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 17,
        "product_name": "Dell Inspiron 3520 Laptop (12th Gen Intel i5, 15.6\" FHD)",
        "brand": "Dell",
        "category": "Electronics",
        "subcategory": "Laptops",
        "description": "FHD 120Hz anti-glare screen with 16GB DDR4 RAM, ExpressCharge, and lift-hinge ergonomic design.",
        "rating": 4.3,
        "review_count": 3900,
        "local_image": "dell-inspiron-3520.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 68900.0, "price": 53990.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 68900.0, "price": 54990.0, "availability": "In Stock"},
            {"platform": "Dell India", "seller": "Dell Direct", "mrp": 68900.0, "price": 54490.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 68900.0, "price": 55990.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 18,
        "product_name": "ASUS Vivobook 15 (AMD Ryzen 7 5800HS, 16GB RAM, 512GB SSD)",
        "brand": "ASUS",
        "category": "Electronics",
        "subcategory": "Laptops",
        "description": "Thin and light laptop with 180-degree lay-flat hinge, fingerprint sensor, and ASUS Antimicrobial Guard.",
        "rating": 4.4,
        "review_count": 4100,
        "local_image": "asus-vivobook-15.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 72990.0, "price": 54990.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 72990.0, "price": 55990.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 72990.0, "price": 56490.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 19,
        "product_name": "Acer Aspire Lite (11th Gen Intel i3, 8GB RAM, 512GB SSD)",
        "brand": "Acer",
        "category": "Electronics",
        "subcategory": "Laptops",
        "description": "Premium metal design body with 15.6-inch Full HD display and Type-C connectivity for everyday work.",
        "rating": 4.2,
        "review_count": 3100,
        "local_image": "acer-aspire-lite.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 42990.0, "price": 28990.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 42990.0, "price": 29490.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 42990.0, "price": 30490.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 20,
        "product_name": "Apple Watch SE (2nd Gen, GPS 40mm) Smartwatch",
        "brand": "Apple",
        "category": "Electronics",
        "subcategory": "Smartwatches",
        "description": "Crash Detection, heart rate tracking, enhanced workout metrics, and water resistant up to 50m.",
        "rating": 4.7,
        "review_count": 8700,
        "local_image": "apple-watch-se.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 29900.0, "price": 25999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 29900.0, "price": 26499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 29900.0, "price": 26990.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 29900.0, "price": 27490.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 21,
        "product_name": "Samsung Galaxy Watch 6 Bluetooth Smartwatch (40mm)",
        "brand": "Samsung",
        "category": "Electronics",
        "subcategory": "Smartwatches",
        "description": "Advanced sleep coaching, body composition analysis, Sapphire Crystal glass, and ECG monitoring.",
        "rating": 4.5,
        "review_count": 4200,
        "local_image": "samsung-galaxy-watch-6.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 33999.0, "price": 19999.0, "availability": "In Stock"}, # Suspicious 41% off
            {"platform": "Samsung", "seller": "Samsung Direct", "mrp": 24999.0, "price": 20499.0, "availability": "In Stock"}, # Genuine baseline
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 33999.0, "price": 20999.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 24999.0, "price": 21490.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 22,
        "product_name": "Noise ColorFit Pulse 2 Max Smartwatch (1.85\" Display)",
        "brand": "Noise",
        "category": "Electronics",
        "subcategory": "Smartwatches",
        "description": "Bluetooth calling with Tru Sync technology, 550 nits peak brightness, and 100 sports modes.",
        "rating": 4.1,
        "review_count": 29400,
        "local_image": "noise-colorfit-pulse-2.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Nexxbase Marketing", "mrp": 5999.0, "price": 1499.0, "availability": "In Stock"}, # Suspicious 75% off
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 5999.0, "price": 1599.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 2499.0, "price": 1549.0, "availability": "In Stock"}, # Genuine baseline
            {"platform": "Meesho", "seller": "SmartStore", "mrp": 6999.0, "price": 1399.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 23,
        "product_name": "boAt Wave Call 2 Smartwatch with Bluetooth Calling",
        "brand": "boAt",
        "category": "Electronics",
        "subcategory": "Smartwatches",
        "description": "1.83-inch HD display with live cricket scores, customized watch faces, and 700+ active modes.",
        "rating": 4.2,
        "review_count": 18200,
        "local_image": "boat-wave-call-2.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 6990.0, "price": 1299.0, "availability": "In Stock"}, # Suspicious 81% off
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 6990.0, "price": 1399.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1999.0, "price": 1349.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 24,
        "product_name": "Logitech MX Master 3S Wireless Performance Mouse",
        "brand": "Logitech",
        "category": "Electronics",
        "subcategory": "Computer Accessories",
        "description": "Quiet clicks with 8K DPI track-on-glass sensor and MagSpeed electromagnetic scrolling wheel.",
        "rating": 4.7,
        "review_count": 8900,
        "local_image": "logitech-mx-master-3s.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 10995.0, "price": 8995.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 10995.0, "price": 9299.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 10995.0, "price": 9490.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 10995.0, "price": 9790.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 25,
        "product_name": "Logitech K380 Multi-Device Bluetooth Wireless Keyboard",
        "brand": "Logitech",
        "category": "Electronics",
        "subcategory": "Computer Accessories",
        "description": "Compact minimalistic keyboard connects up to 3 devices simultaneously with Easy-Switch buttons.",
        "rating": 4.6,
        "review_count": 12300,
        "local_image": "logitech-k380-keyboard.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 3195.0, "price": 2495.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 3195.0, "price": 2599.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 3195.0, "price": 2690.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 26,
        "product_name": "Redragon K552 Kumara RGB Mechanical Gaming Keyboard",
        "brand": "Redragon",
        "category": "Electronics",
        "subcategory": "Gaming",
        "description": "Tenkeyless compact 87-key mechanical keyboard with dustproof custom clicky tactile switches.",
        "rating": 4.4,
        "review_count": 7800,
        "local_image": "redragon-k552-mechanical-keyboard.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Origin Marketing", "mrp": 3999.0, "price": 2599.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 3999.0, "price": 2749.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 3999.0, "price": 2890.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 27,
        "product_name": "Sony PlayStation DualSense Wireless Controller (White)",
        "brand": "Sony",
        "category": "Electronics",
        "subcategory": "Gaming",
        "description": "Haptic feedback, dynamic adaptive triggers, and built-in microphone for PS5 and PC gaming.",
        "rating": 4.8,
        "review_count": 14200,
        "local_image": "sony-dualsense-ps5-controller.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cloudtail India", "mrp": 6390.0, "price": 5490.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 6390.0, "price": 5599.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 6390.0, "price": 5690.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 6390.0, "price": 5790.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 28,
        "product_name": "SanDisk 1TB Extreme Portable External SSD",
        "brand": "SanDisk",
        "category": "Electronics",
        "subcategory": "Computer Accessories",
        "description": "Up to 1050MB/s read speeds with NVMe solid-state performance in a rugged, water-resistant drive.",
        "rating": 4.6,
        "review_count": 9100,
        "local_image": "sandisk-1tb-extreme-portable-ssd.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 16500.0, "price": 10499.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 16500.0, "price": 10899.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 16500.0, "price": 11290.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 29,
        "product_name": "Anker 20000mAh PowerCore Fast-Charging Power Bank",
        "brand": "Anker",
        "category": "Electronics",
        "subcategory": "Computer Accessories",
        "description": "High-capacity portable charger with PowerIQ and VoltageBoost for high-speed charging of multiple devices.",
        "rating": 4.6,
        "review_count": 11200,
        "local_image": "anker-20000mah-power-bank.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Anker Direct", "mrp": 4999.0, "price": 3299.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 4999.0, "price": 3499.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 4999.0, "price": 3590.0, "availability": "In Stock"},
        ],
    },

    # =========================================================================
    # 2. FASHION / FOOTWEAR / HANDBAGS / ACCESSORIES (18 Products)
    # =========================================================================
    {
        "id": 30,
        "product_name": "Allen Solly Men's Slim Fit Cotton Formal Shirt",
        "brand": "Allen Solly",
        "category": "Fashion",
        "subcategory": "Men's Clothing",
        "description": "Wrinkle-resistant pinpoint oxford cotton tailored with a crisp spread collar and long sleeves.",
        "rating": 4.4,
        "review_count": 5200,
        "local_image": "allen-solly-formal-shirt.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1799.0, "price": 1169.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "Aditya Birla Fashion", "mrp": 1799.0, "price": 1249.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Trends", "mrp": 1799.0, "price": 1199.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "FashionWholesale", "mrp": 3499.0, "price": 1099.0, "availability": "In Stock"}, # Suspicious 68% off
        ],
    },
    {
        "id": 31,
        "product_name": "Levi's Men's 511 Slim Fit Stretch Denim Jeans",
        "brand": "Levi's",
        "category": "Fashion",
        "subcategory": "Men's Clothing",
        "description": "Modern slim cut with room to move, crafted in durable stretch denim with iconic 5-pocket styling.",
        "rating": 4.4,
        "review_count": 6800,
        "local_image": "levis-511-slim-fit-jeans.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 2999.0, "price": 1949.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "Levi's Official", "mrp": 2999.0, "price": 2099.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Trends", "mrp": 2999.0, "price": 1999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "OmniJeans", "mrp": 5999.0, "price": 1899.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 32,
        "product_name": "Nike Air Max SC Men's Running Sneakers",
        "brand": "Nike",
        "category": "Fashion",
        "subcategory": "Footwear",
        "description": "Old-school track lines with rich mixture of materials and visible Max Air cushioning unit.",
        "rating": 4.6,
        "review_count": 9100,
        "local_image": "nike-air-max-sc-sneakers.jpg",
        "listings": [
            {"platform": "Nike", "seller": "Nike India", "mrp": 5995.0, "price": 4495.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "Nike Authorized Retail", "mrp": 5995.0, "price": 4599.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 5995.0, "price": 4450.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "ShoeHub", "mrp": 9995.0, "price": 4290.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 33,
        "product_name": "Puma Smash v2 Leather Casual Sneakers",
        "brand": "Puma",
        "category": "Fashion",
        "subcategory": "Footwear",
        "description": "Tennis-inspired silhouette with clean leather upper, cushioned SoftFoam+ sockliner, and rubber outsole.",
        "rating": 4.4,
        "review_count": 7600,
        "local_image": "puma-smash-v2-leather-sneakers.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Puma Sports India", "mrp": 3499.0, "price": 2274.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 3499.0, "price": 2399.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Trends", "mrp": 3499.0, "price": 2300.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "FootwearKing", "mrp": 6999.0, "price": 2199.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 34,
        "product_name": "Adidas Grand Court 2.0 Classic Tennis Sneakers",
        "brand": "Adidas",
        "category": "Fashion",
        "subcategory": "Footwear",
        "description": "Iconic 3-Stripes court sneaker with synthetic leather upper and Cloudfoam Comfort sockliner.",
        "rating": 4.5,
        "review_count": 8200,
        "local_image": "adidas-grand-court-sneakers.jpg",
        "listings": [
            {"platform": "Adidas", "seller": "Adidas India", "mrp": 5599.0, "price": 3899.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 5599.0, "price": 3999.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 5599.0, "price": 3850.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Retail", "mrp": 5599.0, "price": 4099.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 35,
        "product_name": "Campus Men's North Breathable Running Shoes",
        "brand": "Campus",
        "category": "Fashion",
        "subcategory": "Footwear",
        "description": "High-density springy Phylon sole with knitted breathable mesh upper for everyday morning workouts.",
        "rating": 4.2,
        "review_count": 8900,
        "local_image": "campus-north-running-shoes.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 1699.0, "price": 1099.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1699.0, "price": 1149.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1699.0, "price": 1199.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "DirectShoes", "mrp": 2999.0, "price": 999.0, "availability": "In Stock"}, # Suspicious 66% off
        ],
    },
    {
        "id": 36,
        "product_name": "Anouk Women's Floral Embroidered Straight Kurta with Trousers",
        "brand": "Anouk",
        "category": "Fashion",
        "subcategory": "Women's Clothing",
        "description": "Chanderi cotton ethnic festive kurta set featuring intricate golden embroidery with coordinated trousers.",
        "rating": 4.3,
        "review_count": 3400,
        "local_image": "anouk-embroidered-kurta-set.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "RetailNet Pvt Ltd", "mrp": 2799.0, "price": 1399.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Trends", "mrp": 2799.0, "price": 1449.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "EthnicHub", "mrp": 2799.0, "price": 1499.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "TraditionalBazaar", "mrp": 4999.0, "price": 1299.0, "availability": "In Stock"}, # Suspicious 74% off
        ],
    },
    {
        "id": 37,
        "product_name": "W for Woman Geometric Print Cotton Kurti",
        "brand": "W for Woman",
        "category": "Fashion",
        "subcategory": "Women's Clothing",
        "description": "Contemporary mandarin collar ethnic daily-wear kurta with all-over geometric prints and side slits.",
        "rating": 4.3,
        "review_count": 2800,
        "local_image": "w-for-woman-printed-kurta.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "W Official Store", "mrp": 1499.0, "price": 899.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Trends", "mrp": 1499.0, "price": 949.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 1499.0, "price": 929.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 38,
        "product_name": "H&M Floral Print Tiered Summer Dress",
        "brand": "H&M",
        "category": "Fashion",
        "subcategory": "Women's Clothing",
        "description": "Calf-length woven dress with sweetheart neckline, short puff sleeves, and a tiered flared hem.",
        "rating": 4.4,
        "review_count": 2100,
        "local_image": "hm-tiered-floral-summer-dress.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "H&M RetailNet", "mrp": 1999.0, "price": 1599.0, "availability": "In Stock"},
            {"platform": "H&M", "seller": "H&M Online Direct", "mrp": 1999.0, "price": 1649.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Retail", "mrp": 1999.0, "price": 1699.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "FashionBazaar", "mrp": 3999.0, "price": 1499.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 39,
        "product_name": "Zara Relaxed Fit Linen Blend Camp Shirt",
        "brand": "Zara",
        "category": "Fashion",
        "subcategory": "Men's Clothing",
        "description": "Breathable cotton-linen blend fabric shirt with relaxed silhouette and open resort collar.",
        "rating": 4.5,
        "review_count": 1800,
        "local_image": "zara-linen-blend-casual-shirt.jpg",
        "listings": [
            {"platform": "Zara", "seller": "Inditex Official", "mrp": 2990.0, "price": 2690.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "LuxeStudio", "mrp": 2990.0, "price": 2750.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Ajio Luxe", "mrp": 2990.0, "price": 2700.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 40,
        "product_name": "U.S. Polo Assn. Men's Solid Pique Cotton Polo T-Shirt",
        "brand": "U.S. Polo Assn.",
        "category": "Fashion",
        "subcategory": "Men's Clothing",
        "description": "Classic pique weave cotton polo with signature embroidered logo at left chest and ribbed collar.",
        "rating": 4.4,
        "review_count": 5900,
        "local_image": "us-polo-assn-pique-polo.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Arvind Fashions", "mrp": 1599.0, "price": 959.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1599.0, "price": 999.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Trends", "mrp": 1599.0, "price": 1020.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "DealMaster", "mrp": 2999.0, "price": 899.0, "availability": "In Stock"}, # Suspicious 70% off
        ],
    },
    {
        "id": 41,
        "product_name": "Roadster Men's Pure Cotton Casual Crew-Neck T-Shirt",
        "brand": "Roadster",
        "category": "Fashion",
        "subcategory": "Men's Clothing",
        "description": "Pre-washed 100% bio-wash combed cotton round neck casual everyday basic tee.",
        "rating": 4.1,
        "review_count": 18400,
        "local_image": "roadster-crew-neck-tshirt.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "RetailNet Pvt Ltd", "mrp": 699.0, "price": 349.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 699.0, "price": 369.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "DailyWear Hub", "mrp": 1299.0, "price": 319.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 42,
        "product_name": "Forever 21 Women's Square Neck Ribbed Knit Crop Top",
        "brand": "Forever 21",
        "category": "Fashion",
        "subcategory": "Women's Clothing",
        "description": "Stretch ribbed knit top with fitted silhouette and flattering square neckline for casual styling.",
        "rating": 4.2,
        "review_count": 2400,
        "local_image": "forever-21-crop-top.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 999.0, "price": 599.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Trends", "mrp": 999.0, "price": 649.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "FashionWorld", "mrp": 999.0, "price": 620.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 43,
        "product_name": "Marks & Spencer Men's Stretch Cotton Casual Chinos",
        "brand": "Marks & Spencer",
        "category": "Fashion",
        "subcategory": "Men's Clothing",
        "description": "Soft breathable cotton chinos featuring an expandable waistband and clean flat-front tailoring.",
        "rating": 4.5,
        "review_count": 2100,
        "local_image": "marks-spencer-cotton-chinos.jpg",
        "listings": [
            {"platform": "Myntra", "seller": "Marks & Spencer India", "mrp": 2499.0, "price": 1749.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Ajio Luxe", "mrp": 2499.0, "price": 1799.0, "availability": "In Stock"},
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 2499.0, "price": 1850.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 44,
        "product_name": "Lavie Betula Women's Faux Leather Structured Handbag",
        "brand": "Lavie",
        "category": "Fashion",
        "subcategory": "Handbags",
        "description": "Dual top handles and detachable shoulder strap with 2 large compartments and inner zip pocket.",
        "rating": 4.3,
        "review_count": 4800,
        "local_image": "lavie-betula-women-handbag.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Bagzone Lifestyles", "mrp": 3990.0, "price": 1799.0, "availability": "In Stock"}, # Suspicious 55% off
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 3990.0, "price": 1899.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Nykaa Fashion", "seller": "Nykaa E-Retail", "mrp": 2499.0, "price": 1850.0, "availability": "In Stock"}, # Genuine baseline
            {"platform": "Flipkart", "seller": "HandbagStudio", "mrp": 5990.0, "price": 1699.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 45,
        "product_name": "Caprese Women's Top-Handle Satchel Bag",
        "brand": "Caprese",
        "category": "Fashion",
        "subcategory": "Handbags",
        "description": "Chic faux leather exterior with custom hardware, back slip pocket, and lined interior organiser.",
        "rating": 4.4,
        "review_count": 3100,
        "local_image": "caprese-satchel-handbag.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "VIP Industries", "mrp": 4299.0, "price": 2149.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 4299.0, "price": 2299.0, "availability": "In Stock"},
            {"platform": "Ajio", "seller": "Reliance Retail", "mrp": 4299.0, "price": 2249.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 46,
        "product_name": "WildHorn Genuine Leather Men's Bi-Fold RFID Wallet",
        "brand": "WildHorn",
        "category": "Fashion",
        "subcategory": "Accessories",
        "description": "Handcrafted top-grain cowhide leather with 9 card slots, 2 currency compartments, and RFID blocking.",
        "rating": 4.4,
        "review_count": 14200,
        "local_image": "wildhorn-leather-wallet.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Leatherman Fashion", "mrp": 1499.0, "price": 599.0, "availability": "In Stock"}, # Suspicious 60% off
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 1499.0, "price": 649.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 899.0, "price": 629.0, "availability": "In Stock"}, # Genuine baseline
        ],
    },
    {
        "id": 47,
        "product_name": "Safari Seeker 30L Casual Travel Laptop Backpack",
        "brand": "Safari",
        "category": "Fashion",
        "subcategory": "Bags",
        "description": "Ergonomic rain-resistant fabric with padded 15.6-inch laptop sleeve and easy-access front pocket.",
        "rating": 4.3,
        "review_count": 8900,
        "local_image": "safari-seeker-laptop-backpack.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Safari Industries", "mrp": 2899.0, "price": 1199.0, "availability": "In Stock"}, # Suspicious 58% off
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 2899.0, "price": 1249.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1599.0, "price": 1219.0, "availability": "In Stock"}, # Genuine baseline
        ],
    },

    # =========================================================================
    # 3. BEAUTY / SKINCARE / HAIRCARE (16 Products)
    # =========================================================================
    {
        "id": 48,
        "product_name": "Maybelline New York Super Stay Matte Ink Liquid Lipstick",
        "brand": "Maybelline New York",
        "category": "Beauty",
        "subcategory": "Makeup",
        "description": "Up to 16-hour saturated liquid matte finish with precision arrow applicator.",
        "rating": 4.5,
        "review_count": 8420,
        "local_image": "maybelline-superstay-matte-ink.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cloudtail India", "mrp": 650.0, "price": 374.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 650.0, "price": 399.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet Pvt Ltd", "mrp": 650.0, "price": 389.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 899.0, "price": 410.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 49,
        "product_name": "Lakmé 9 to 5 Primer + Matte Lip Color",
        "brand": "Lakmé",
        "category": "Beauty",
        "subcategory": "Makeup",
        "description": "Built-in primer with intense matte color payoff for smooth, crease-free wear.",
        "rating": 4.3,
        "review_count": 6120,
        "local_image": "lakme-9to5-matte-lip-color.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 650.0, "price": 599.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 650.0, "price": 615.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 650.0, "price": 589.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "Flashtech Retail", "mrp": 1199.0, "price": 620.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 50,
        "product_name": "Maybelline New York Fit Me Matte + Poreless Liquid Foundation",
        "brand": "Maybelline New York",
        "category": "Beauty",
        "subcategory": "Makeup",
        "description": "Lightweight liquid foundation that refines pores and leaves a natural seamless matte finish.",
        "rating": 4.4,
        "review_count": 12400,
        "local_image": "maybelline-fit-me-foundation.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cloudtail India", "mrp": 629.0, "price": 440.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 629.0, "price": 465.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 629.0, "price": 450.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "IndiFlashMart", "mrp": 1299.0, "price": 435.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 51,
        "product_name": "Maybelline New York Colossal Waterproof Mascara",
        "brand": "Maybelline New York",
        "category": "Beauty",
        "subcategory": "Makeup",
        "description": "Mega brush instantly delivers 2x volume without clumps, 100% waterproof wear.",
        "rating": 4.5,
        "review_count": 9150,
        "local_image": "maybelline-colossal-mascara.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 449.0, "price": 314.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 449.0, "price": 339.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 449.0, "price": 325.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 799.0, "price": 320.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 52,
        "product_name": "Lakmé Eyeconic Waterproof Liquid Eyeliner",
        "brand": "Lakmé",
        "category": "Beauty",
        "subcategory": "Makeup",
        "description": "Deep black smudge-proof waterproof liquid liner with easy-glide precision tip.",
        "rating": 4.3,
        "review_count": 7800,
        "local_image": "lakme-eyeconic-eyeliner.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 275.0, "price": 199.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa Direct", "mrp": 275.0, "price": 220.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Express", "mrp": 275.0, "price": 205.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 550.0, "price": 210.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 53,
        "product_name": "Minimalist 10% Vitamin C Brightening Face Serum",
        "brand": "Minimalist",
        "category": "Beauty",
        "subcategory": "Skincare",
        "description": "Formulated with Centella water to reduce dullness, dark spots, and oxidative damage.",
        "rating": 4.6,
        "review_count": 9400,
        "local_image": "minimalist-10-vitamin-c-serum.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Minimalist Official", "mrp": 699.0, "price": 664.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 699.0, "price": 679.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 699.0, "price": 664.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "FlashRetail", "mrp": 1299.0, "price": 650.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 54,
        "product_name": "L'Oreal Paris Revitalift 1.5% Hyaluronic Acid Serum",
        "brand": "L'Oreal Paris",
        "category": "Beauty",
        "subcategory": "Skincare",
        "description": "Deeply hydrates and plumps skin instantly, visibly reducing fine lines.",
        "rating": 4.5,
        "review_count": 8100,
        "local_image": "loreal-hyaluronic-acid-serum.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 999.0, "price": 699.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 999.0, "price": 749.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 999.0, "price": 719.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1599.0, "price": 680.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 55,
        "product_name": "The Derma Co 10% Niacinamide Face Serum",
        "brand": "The Derma Co",
        "category": "Beauty",
        "subcategory": "Skincare",
        "description": "Formulated with zinc PCA to fade acne marks, control excess oil, and refine pores.",
        "rating": 4.4,
        "review_count": 6800,
        "local_image": "the-derma-co-10-niacinamide.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Honasa Consumer", "mrp": 599.0, "price": 509.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 599.0, "price": 539.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 599.0, "price": 519.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "DealBazaar", "mrp": 1199.0, "price": 490.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 56,
        "product_name": "Aqualogica Radiance+ Dewy Sunscreen SPF 50+ PA++++",
        "brand": "Aqualogica",
        "category": "Beauty",
        "subcategory": "Skincare",
        "description": "Ultra-light water gel sunscreen with watermelon & niacinamide for zero white cast.",
        "rating": 4.5,
        "review_count": 7200,
        "local_image": "aqualogica-glow-dewy-sunscreen.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Honasa Consumer", "mrp": 399.0, "price": 339.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 399.0, "price": 359.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 399.0, "price": 349.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperStore", "mrp": 799.0, "price": 330.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 57,
        "product_name": "Dot & Key Ceramides & Hyaluronic Skin Barrier Repair Moisturizer",
        "brand": "Dot & Key",
        "category": "Beauty",
        "subcategory": "Skincare",
        "description": "Nourishing daily face cream with 5 essential ceramides and Japanese rice water.",
        "rating": 4.5,
        "review_count": 5100,
        "local_image": "dot-and-key-ceramides-moisturizer.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Dot & Key Official", "mrp": 395.0, "price": 335.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 395.0, "price": 355.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 395.0, "price": 340.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "FastTrade", "mrp": 799.0, "price": 320.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 58,
        "product_name": "Cetaphil Gentle Skin Cleanser for Dry & Sensitive Skin",
        "brand": "Cetaphil",
        "category": "Beauty",
        "subcategory": "Skincare",
        "description": "Hydrating, non-foaming dermatological formula with niacinamide and panthenol.",
        "rating": 4.7,
        "review_count": 14500,
        "local_image": "cetaphil-gentle-skin-cleanser.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 630.0, "price": 535.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 630.0, "price": 567.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 630.0, "price": 550.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "MegaHealth", "mrp": 1199.0, "price": 525.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 59,
        "product_name": "Garnier Skin Naturals Micellar Cleansing Water",
        "brand": "Garnier",
        "category": "Beauty",
        "subcategory": "Skincare",
        "description": "All-in-one gentle rinse-free cleanser that lifts away dirt, oil, and makeup.",
        "rating": 4.5,
        "review_count": 9800,
        "local_image": "garnier-micellar-cleansing-water.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 299.0, "price": 209.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 299.0, "price": 239.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 299.0, "price": 225.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 599.0, "price": 200.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 60,
        "product_name": "L'Oreal Paris Extraordinary Oil Hair Serum",
        "brand": "L'Oreal Paris",
        "category": "Beauty",
        "subcategory": "Haircare",
        "description": "Multi-use serum infused with 6 precious floral oils for instant shine and frizz control.",
        "rating": 4.5,
        "review_count": 8700,
        "local_image": "loreal-extraordinary-oil-hair-serum.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 649.0, "price": 454.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 649.0, "price": 486.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 649.0, "price": 469.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1299.0, "price": 440.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 61,
        "product_name": "Tresemme Keratin Smooth Anti-Frizz Hair Mask",
        "brand": "Tresemme",
        "category": "Beauty",
        "subcategory": "Haircare",
        "description": "Deep conditioning treatment with keratin and marula oil for salon-smooth finish.",
        "rating": 4.4,
        "review_count": 4200,
        "local_image": "tresemme-keratin-smooth-hair-mask.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 600.0, "price": 450.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 600.0, "price": 480.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 600.0, "price": 465.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "OmniRetail", "mrp": 1199.0, "price": 440.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 62,
        "product_name": "Bare Anatomy Anti-Dandruff Salicylic Acid Clarifying Shampoo",
        "brand": "Bare Anatomy",
        "category": "Beauty",
        "subcategory": "Haircare",
        "description": "Dermatologically tested clarifying shampoo targeting flaky, itchy scalp buildup.",
        "rating": 4.4,
        "review_count": 3900,
        "local_image": "bare-anatomy-anti-dandruff-shampoo.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Innovist Official", "mrp": 599.0, "price": 509.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 599.0, "price": 539.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Store", "mrp": 599.0, "price": 525.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "FastRetail", "mrp": 1199.0, "price": 489.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 63,
        "product_name": "Nivea Nourishing Body Milk 48-Hour Deep Moisture Lotion",
        "brand": "Nivea",
        "category": "Beauty",
        "subcategory": "Personal Care",
        "description": "Deep moisture serum and almond oil formulation providing 48-hour intense hydration.",
        "rating": 4.6,
        "review_count": 12800,
        "local_image": "nivea-nourishing-body-milk.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 499.0, "price": 349.0, "availability": "In Stock"},
            {"platform": "Nykaa", "seller": "Nykaa E-Retail", "mrp": 499.0, "price": 399.0, "availability": "In Stock"},
            {"platform": "Purplle", "seller": "Purplle Fulfilled", "mrp": 499.0, "price": 375.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 899.0, "price": 340.0, "availability": "In Stock"}, # Suspicious
        ],
    },

    # =========================================================================
    # 4. HOME & KITCHEN (16 Products)
    # =========================================================================
    {
        "id": 64,
        "product_name": "Philips Digital Air Fryer HD9252 with Rapid Air Technology",
        "brand": "Philips",
        "category": "Home & Kitchen",
        "subcategory": "Small Appliances",
        "description": "Cook with up to 90% less fat. Touchscreen with 7 presets including keep-warm function.",
        "rating": 4.5,
        "review_count": 8900,
        "local_image": "philips-digital-air-fryer.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 11995.0, "price": 7999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 11995.0, "price": 8299.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 11995.0, "price": 8490.0, "availability": "In Stock"},
            {"platform": "Reliance Digital", "seller": "Reliance Retail", "mrp": 11995.0, "price": 8690.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "KitchenStore", "mrp": 18999.0, "price": 7490.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 65,
        "product_name": "Prestige 1.5 Litre Stainless Steel Electric Kettle",
        "brand": "Prestige",
        "category": "Home & Kitchen",
        "subcategory": "Small Appliances",
        "description": "Concealed heating element with 360-degree swivel base, auto cut-off, and locking lid.",
        "rating": 4.3,
        "review_count": 24100,
        "local_image": "prestige-electric-kettle.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 1245.0, "price": 749.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 1245.0, "price": 799.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1245.0, "price": 820.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "HomeBazaar", "mrp": 2499.0, "price": 699.0, "availability": "In Stock"}, # Suspicious 72% off
        ],
    },
    {
        "id": 66,
        "product_name": "Bajaj Rex 500W Mixer Grinder with 3 Stainless Steel Jars",
        "brand": "Bajaj",
        "category": "Home & Kitchen",
        "subcategory": "Small Appliances",
        "description": "Durable 500W Titan motor with vacuum feet, overload protector, and multi-functional blade system.",
        "rating": 4.2,
        "review_count": 18400,
        "local_image": "bajaj-rex-mixer-grinder.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 3210.0, "price": 1999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 3210.0, "price": 2099.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 3210.0, "price": 2190.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "KitchenMegaMart", "mrp": 5999.0, "price": 1890.0, "availability": "In Stock"}, # Suspicious 68% off
        ],
    },
    {
        "id": 67,
        "product_name": "NESCAFE E Smart Coffee Maker & Travel Mug",
        "brand": "Nescafe",
        "category": "Home & Kitchen",
        "subcategory": "Small Appliances",
        "description": "Bluetooth-connected smart coffee maker prepares hot and cold frothy beverages in under 90 seconds.",
        "rating": 4.4,
        "review_count": 3200,
        "local_image": "nescafe-e-smart-coffee-maker.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Nestle Direct", "mrp": 6500.0, "price": 4999.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 6500.0, "price": 5299.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 6500.0, "price": 5490.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 68,
        "product_name": "Prestige Omega Deluxe Granite Non-Stick 3-Piece Cookware Set",
        "brand": "Prestige",
        "category": "Home & Kitchen",
        "subcategory": "Cookware",
        "description": "5-layer non-stick coating suitable for gas and induction cooktops. Includes fry pan, omni tawa, and kadai.",
        "rating": 4.4,
        "review_count": 11200,
        "local_image": "prestige-omega-deluxe-cookware-set.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 4380.0, "price": 2399.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 4380.0, "price": 2549.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 4380.0, "price": 2690.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "CookwareHub", "mrp": 7999.0, "price": 2199.0, "availability": "In Stock"}, # Suspicious 72% off
        ],
    },
    {
        "id": 69,
        "product_name": "Hawkins Futura Hard Anodized Non-Stick Deep Frying Pan",
        "brand": "Hawkins",
        "category": "Home & Kitchen",
        "subcategory": "Cookware",
        "description": "Hard-anodized surface with stay-cool rosewood handle, PFOA-free non-stick surface, and glass lid.",
        "rating": 4.6,
        "review_count": 5900,
        "local_image": "hawkins-futura-non-stick-frying-pan.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Hawkins Official", "mrp": 1975.0, "price": 1699.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 1975.0, "price": 1749.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1975.0, "price": 1799.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 70,
        "product_name": "Milton Thermosteel 1000ml Vacuum Insulated Flask Bottle",
        "brand": "Milton",
        "category": "Home & Kitchen",
        "subcategory": "Kitchen Accessories",
        "description": "Double-walled vacuum insulated flask keeps beverages hot or cold for 24 hours. 100% rust-free steel.",
        "rating": 4.5,
        "review_count": 21800,
        "local_image": "milton-thermosteel-water-bottle.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 1190.0, "price": 899.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1190.0, "price": 949.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1190.0, "price": 999.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "DailyEssentials", "mrp": 2199.0, "price": 820.0, "availability": "In Stock"}, # Suspicious 62% off
        ],
    },
    {
        "id": 71,
        "product_name": "Cello Checkers PET Airtight Kitchen Storage Canister Set of 18",
        "brand": "Cello",
        "category": "Home & Kitchen",
        "subcategory": "Storage",
        "description": "BPA-free 100% food-grade canisters with textured checkered design and easy-open twist lids.",
        "rating": 4.3,
        "review_count": 14700,
        "local_image": "cello-checkers-plastic-container-set.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 1395.0, "price": 799.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 1395.0, "price": 849.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "KitchenWorld", "mrp": 2499.0, "price": 749.0, "availability": "In Stock"}, # Suspicious 70% off
        ],
    },
    {
        "id": 72,
        "product_name": "Bombay Dyeing Pure Cotton Double Bedsheet with 2 Pillow Covers",
        "brand": "Bombay Dyeing",
        "category": "Home & Kitchen",
        "subcategory": "Bedding",
        "description": "100% pure breathable cotton bedsheet with 200 thread count and color-fast reactive prints.",
        "rating": 4.4,
        "review_count": 8200,
        "local_image": "bombay-dyeing-cotton-double-bedsheet.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Bombay Dyeing Retail", "mrp": 1999.0, "price": 1299.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1999.0, "price": 1349.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1999.0, "price": 1399.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "HomeLinen", "mrp": 3999.0, "price": 1199.0, "availability": "In Stock"}, # Suspicious 70% off
        ],
    },
    {
        "id": 73,
        "product_name": "Wakefit Set of 2 Premium Hollow Fiber Sleeping Pillows",
        "brand": "Wakefit",
        "category": "Home & Kitchen",
        "subcategory": "Bedding",
        "description": "Plush microfiber filling designed for ergonomic neck support and pressure relief during sleep.",
        "rating": 4.5,
        "review_count": 16400,
        "local_image": "wakefit-hollow-fiber-sleeping-pillows.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Wakefit Official", "mrp": 1299.0, "price": 799.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1299.0, "price": 849.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1299.0, "price": 899.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 74,
        "product_name": "Wipro Garnet 10W Dimmable LED Desk Study Table Lamp",
        "brand": "Wipro",
        "category": "Home & Kitchen",
        "subcategory": "Home Decor",
        "description": "Touch control desk lamp with 3 color tuning modes (warm white, neutral, cool day light) and flexible neck.",
        "rating": 4.5,
        "review_count": 9100,
        "local_image": "wipro-garnet-10w-led-table-lamp.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 1899.0, "price": 1199.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1899.0, "price": 1249.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1899.0, "price": 1290.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 75,
        "product_name": "SAF Hexagon Floating Wooden Wall Shelves Set of 3",
        "brand": "SAF",
        "category": "Home & Kitchen",
        "subcategory": "Home Decor",
        "description": "Modern geometric floating shelves crafted in engineered wood with matte walnut finish.",
        "rating": 4.3,
        "review_count": 4200,
        "local_image": "saf-wood-craft-wall-art-decor.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "SAF Crafts", "mrp": 1499.0, "price": 699.0, "availability": "In Stock"}, # Suspicious 53% off
            {"platform": "Flipkart", "seller": "DecorBazaar", "mrp": 1499.0, "price": 749.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "WallDesigns", "mrp": 2999.0, "price": 649.0, "availability": "In Stock"}, # Suspicious 78% off
        ],
    },
    {
        "id": 76,
        "product_name": "Kuber Industries Non-Woven Foldable Wardrobe Clothes Organizer",
        "brand": "Kuber Industries",
        "category": "Home & Kitchen",
        "subcategory": "Storage",
        "description": "Heavy-duty fabric storage bin with transparent viewing window and reinforced carry handles.",
        "rating": 4.2,
        "review_count": 11800,
        "local_image": "kuber-industries-wardrobe-organizer.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Kuber Retail", "mrp": 899.0, "price": 399.0, "availability": "In Stock"}, # Suspicious 55% off
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 899.0, "price": 429.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "StorageDirect", "mrp": 1799.0, "price": 349.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 77,
        "product_name": "Urban Space 100% Cotton Set of 5 Textured Cushion Covers (16x16)",
        "brand": "Urban Space",
        "category": "Home & Kitchen",
        "subcategory": "Home Decor",
        "description": "Breathable woven cotton fabric with concealed zipper closures and contemporary solid textures.",
        "rating": 4.4,
        "review_count": 3900,
        "local_image": "urban-space-linen-cushion-covers.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Urban Space Store", "mrp": 1299.0, "price": 799.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1299.0, "price": 849.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "DecorBazaar", "mrp": 1299.0, "price": 820.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 78,
        "product_name": "Pigeon by Stovekraft Sheen 1800W Induction Cooktop",
        "brand": "Pigeon",
        "category": "Home & Kitchen",
        "subcategory": "Small Appliances",
        "description": "7 preset Indian cooking menus, dual heat sensors, auto shut-off, and crystal glass top surface.",
        "rating": 4.3,
        "review_count": 14900,
        "local_image": "pigeon-sheen-induction-cooktop.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Stovekraft Direct", "mrp": 3195.0, "price": 1899.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 3195.0, "price": 1949.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 3195.0, "price": 2090.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "AppliancePoint", "mrp": 4999.0, "price": 1799.0, "availability": "In Stock"}, # Suspicious 64% off
        ],
    },
    {
        "id": 79,
        "product_name": "KENT Instant Electric Egg Boiler with 3 Boiling Modes",
        "brand": "KENT",
        "category": "Home & Kitchen",
        "subcategory": "Small Appliances",
        "description": "Stainless steel heating plate boils up to 7 eggs at once with soft, medium, and hard boiling options.",
        "rating": 4.4,
        "review_count": 7600,
        "local_image": "kent-instant-egg-boiler.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 1800.0, "price": 1199.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1800.0, "price": 1249.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1800.0, "price": 1290.0, "availability": "In Stock"},
        ],
    },

    # =========================================================================
    # 5. SPORTS & TRAVEL (10 Products)
    # =========================================================================
    {
        "id": 80,
        "product_name": "Boldfit 6mm TPE Anti-Skid Yoga Mat with Carrying Strap",
        "brand": "Boldfit",
        "category": "Sports & Travel",
        "subcategory": "Fitness",
        "description": "Eco-friendly non-toxic dual-sided textured grip yoga mat for home floor workouts, pilates, and stretching.",
        "rating": 4.5,
        "review_count": 18900,
        "local_image": "boldfit-yoga-mat-anti-skid.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Boldfit Official", "mrp": 1999.0, "price": 999.0, "availability": "In Stock"}, # Suspicious 50% off
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1999.0, "price": 1049.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 1299.0, "price": 1029.0, "availability": "In Stock"}, # Genuine baseline
        ],
    },
    {
        "id": 81,
        "product_name": "Kore PVC 10kg Hex Dumbbell Combo Set for Home Gym",
        "brand": "Kore",
        "category": "Sports & Travel",
        "subcategory": "Fitness",
        "description": "Anti-roll hexagonal dumbbell set with steel inserts and non-slip knurled grip handles.",
        "rating": 4.2,
        "review_count": 12400,
        "local_image": "kore-hex-pvc-dumbbells-set.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Kore Sports", "mrp": 1990.0, "price": 799.0, "availability": "In Stock"}, # Suspicious 60% off
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 1990.0, "price": 849.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "FitnessMart", "mrp": 3499.0, "price": 749.0, "availability": "In Stock"}, # Suspicious 78% off
        ],
    },
    {
        "id": 82,
        "product_name": "Burnlab Latex Resistance Exercise Loop Bands Set of 5",
        "brand": "Burnlab",
        "category": "Sports & Travel",
        "subcategory": "Fitness",
        "description": "100% natural Malaysian latex bands in 5 color-coded resistance levels from extra-light to extra-heavy.",
        "rating": 4.5,
        "review_count": 6800,
        "local_image": "burnlab-resistance-loop-bands.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Burnlab Sports", "mrp": 999.0, "price": 549.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 999.0, "price": 599.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 999.0, "price": 579.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 83,
        "product_name": "Nivia Storm Rubber Moulded Size 5 Match Football",
        "brand": "Nivia",
        "category": "Sports & Travel",
        "subcategory": "Sports",
        "description": "Rubberized durable outer layer with butyl bladder for high air retention on rough ground and turf.",
        "rating": 4.4,
        "review_count": 14200,
        "local_image": "nivia-storm-football.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 665.0, "price": 499.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 665.0, "price": 520.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 665.0, "price": 540.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 84,
        "product_name": "Yonex ZR 100 Light Aluminium Badminton Racket with Full Cover",
        "brand": "Yonex",
        "category": "Sports & Travel",
        "subcategory": "Sports",
        "description": "Isometric head shape expands sweet spot for consistent accuracy on all smashes and returns.",
        "rating": 4.3,
        "review_count": 21300,
        "local_image": "yonex-zr-100-light-badminton-racket.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Sunrise Sports India", "mrp": 990.0, "price": 599.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 990.0, "price": 649.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "SportsZone", "mrp": 1999.0, "price": 549.0, "availability": "In Stock"}, # Suspicious 72% off
        ],
    },
    {
        "id": 85,
        "product_name": "MRF Genius Grand Edition Kashmir Willow Adult Cricket Bat",
        "brand": "MRF",
        "category": "Sports & Travel",
        "subcategory": "Sports",
        "description": "Curved blade with thick contoured edges and imported cane handle providing optimum balance and drive.",
        "rating": 4.3,
        "review_count": 5400,
        "local_image": "mrf-genius-grand-edition-cricket-bat.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "MRF Sports Direct", "mrp": 2499.0, "price": 1699.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 2499.0, "price": 1749.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "CricketHub", "mrp": 4999.0, "price": 1599.0, "availability": "In Stock"}, # Suspicious 68% off
        ],
    },
    {
        "id": 86,
        "product_name": "American Tourister Ivy 55cm Polypropylene Cabin Trolley Suitcase",
        "brand": "American Tourister",
        "category": "Sports & Travel",
        "subcategory": "Luggage",
        "description": "Scratch-resistant lightweight polypropylene hardshell with recessed 3-dial TSA lock and 360-degree wheels.",
        "rating": 4.5,
        "review_count": 11800,
        "local_image": "american-tourister-ivy-cabin-luggage.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Samsonite South Asia", "mrp": 7500.0, "price": 2899.0, "availability": "In Stock"}, # Suspicious 61% off
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 7500.0, "price": 2999.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 3999.0, "price": 2949.0, "availability": "In Stock"}, # Genuine baseline
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 3999.0, "price": 3190.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 87,
        "product_name": "Safari Thorium 68cm Scratch-Resistant Medium Check-in Trolley",
        "brand": "Safari",
        "category": "Sports & Travel",
        "subcategory": "Luggage",
        "description": "Durable polycarbonate hard luggage with dual spinner wheels and fixed combination lock.",
        "rating": 4.4,
        "review_count": 8200,
        "local_image": "safari-thorium-check-in-suitcase.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Safari Industries", "mrp": 9999.0, "price": 3499.0, "availability": "In Stock"}, # Suspicious 65% off
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 9999.0, "price": 3699.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 4999.0, "price": 3549.0, "availability": "In Stock"}, # Genuine baseline
        ],
    },
    {
        "id": 88,
        "product_name": "F Gear Military 45L Tactical Travel Rucksack Backpack",
        "brand": "F Gear",
        "category": "Sports & Travel",
        "subcategory": "Luggage",
        "description": "Multi-compartment outdoor adventure rucksack with integrated rain cover and ergonomic lumbar strap.",
        "rating": 4.3,
        "review_count": 6100,
        "local_image": "f-gear-military-travel-backpack.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "F Gear Official", "mrp": 3150.0, "price": 1499.0, "availability": "In Stock"}, # Suspicious 52% off
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 3150.0, "price": 1599.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "TravelGear", "mrp": 4999.0, "price": 1399.0, "availability": "In Stock"}, # Suspicious 72% off
        ],
    },
    {
        "id": 89,
        "product_name": "Targus Ergonomic Contoured Memory Foam Travel Neck Pillow",
        "brand": "Targus",
        "category": "Sports & Travel",
        "subcategory": "Travel Accessories",
        "description": "High-density responsive memory foam provides 360-degree head and chin support with washable velvet cover.",
        "rating": 4.4,
        "review_count": 3400,
        "local_image": "targus-memory-foam-neck-pillow.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 1499.0, "price": 899.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 1499.0, "price": 949.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 1499.0, "price": 990.0, "availability": "In Stock"},
        ],
    },

    # =========================================================================
    # 6. JEWELLERY & WATCHES (6 Products)
    # =========================================================================
    {
        "id": 90,
        "product_name": "Sukkhi Women's Gold Plated Necklace Set",
        "brand": "Sukkhi",
        "category": "Jewellery & Watches",
        "subcategory": "Jewellery",
        "description": "Classic bridal gold-plated Australian diamond necklace with matching drop jhumki earrings.",
        "rating": 4.1,
        "review_count": 4120,
        "local_image": "sukkhi-gold-necklace.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Sukkhi Fashion", "mrp": 999.0, "price": 284.0, "availability": "In Stock"}, # Suspicious 71.6% off
            {"platform": "Flipkart", "seller": "RetailTrend", "mrp": 1299.0, "price": 299.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Meesho", "seller": "DirectJewels", "mrp": 899.0, "price": 275.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Myntra", "seller": "Sukkhi Official", "mrp": 1499.0, "price": 349.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 91,
        "product_name": "Zaveri Pearls Kundan Choker Necklace Set",
        "brand": "Zaveri Pearls",
        "category": "Jewellery & Watches",
        "subcategory": "Jewellery",
        "description": "Antique gold-toned green Kundan bridal choker necklace set adorned with delicate cluster pearls.",
        "rating": 4.4,
        "review_count": 3890,
        "local_image": "zaveri-kundan-set.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Zaveri Pearls Direct", "mrp": 2995.0, "price": 379.0, "availability": "In Stock"}, # Suspicious 87.3% off
            {"platform": "Myntra", "seller": "Zaveri Pearls Official", "mrp": 2895.0, "price": 419.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Nykaa", "seller": "Nykaa Fashion", "mrp": 2995.0, "price": 449.0, "availability": "In Stock"}, # Suspicious
            {"platform": "Flipkart", "seller": "RoyalBazaar", "mrp": 2995.0, "price": 399.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 92,
        "product_name": "Titan Neo Analog Black Dial Men's Quartz Stainless Steel Watch",
        "brand": "Titan",
        "category": "Jewellery & Watches",
        "subcategory": "Watches",
        "description": "Classic black dial in a solid stainless steel case with mineral glass and water resistance up to 50m.",
        "rating": 4.5,
        "review_count": 8700,
        "local_image": "titan-neo-analog-mens-watch.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Titan Company Ltd", "mrp": 4295.0, "price": 3220.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 4295.0, "price": 3399.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 4295.0, "price": 3349.0, "availability": "In Stock"},
            {"platform": "Tata CLiQ", "seller": "Tata Luxury", "mrp": 4295.0, "price": 3436.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 93,
        "product_name": "Fastrack Reflex Play Smartwatch with 1.3\" AMOLED Display",
        "brand": "Fastrack",
        "category": "Jewellery & Watches",
        "subcategory": "Watches",
        "description": "Vibrant round AMOLED screen with Always-On display, Bluetooth calling, and animated watch faces.",
        "rating": 4.3,
        "review_count": 5200,
        "local_image": "fastrack-reflex-play-smartwatch.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Titan Company Ltd", "mrp": 7995.0, "price": 3995.0, "availability": "In Stock"}, # Suspicious 50% off
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 7995.0, "price": 4299.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 7995.0, "price": 4199.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 94,
        "product_name": "GIVA 925 Sterling Silver Classic Solitaire Zircon Bracelet",
        "brand": "GIVA",
        "category": "Jewellery & Watches",
        "subcategory": "Jewellery",
        "description": "Hallmarked 925 sterling silver with sparkling AAA+ Swiss cubic zirconia stones and lobster claw clasp.",
        "rating": 4.6,
        "review_count": 3100,
        "local_image": "giva-925-sterling-silver-zircon-bracelet.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "GIVA Jewellery", "mrp": 2999.0, "price": 1999.0, "availability": "In Stock"},
            {"platform": "GIVA", "seller": "GIVA Direct", "mrp": 2999.0, "price": 2099.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 2999.0, "price": 2199.0, "availability": "In Stock"},
            {"platform": "Nykaa Fashion", "seller": "Nykaa E-Retail", "mrp": 2999.0, "price": 2249.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 95,
        "product_name": "Fossil Grant Chronograph Blue Leather Strap Men's Watch",
        "brand": "Fossil",
        "category": "Jewellery & Watches",
        "subcategory": "Watches",
        "description": "Vintage Roman numerals on rich blue sunray dial with genuine navy blue leather strap and stop-watch timing.",
        "rating": 4.6,
        "review_count": 4800,
        "local_image": "fossil-grant-chronograph-mens-watch.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Fossil India", "mrp": 12495.0, "price": 8995.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 12495.0, "price": 9299.0, "availability": "In Stock"},
            {"platform": "Tata CLiQ", "seller": "Tata Luxury", "mrp": 12495.0, "price": 9490.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "TimepieceHub", "mrp": 17995.0, "price": 8490.0, "availability": "In Stock"}, # Suspicious
        ],
    },

    # =========================================================================
    # 7. BOOKS & STATIONERY (5 Products)
    # =========================================================================
    {
        "id": 96,
        "product_name": "Classmate Pulse 6-Subject Spiral Bound A4 Notebooks Pack of 3",
        "brand": "Classmate",
        "category": "Books & Stationery",
        "subcategory": "Stationery",
        "description": "300-page spiral-bound notebooks with movable poly divider sheets and bright elemental chlorine-free paper.",
        "rating": 4.6,
        "review_count": 8200,
        "local_image": "classmate-pulse-spiral-notebooks-pack.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "ITC Direct", "mrp": 540.0, "price": 420.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 540.0, "price": 445.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "StationeryHub", "mrp": 899.0, "price": 399.0, "availability": "In Stock"}, # Suspicious
        ],
    },
    {
        "id": 97,
        "product_name": "Parker Vector Matte Black Chrome Trim Rollerball Pen",
        "brand": "Parker",
        "category": "Books & Stationery",
        "subcategory": "Stationery",
        "description": "Iconic arrow clip design with durable epoxy resin body and smooth ultra-consistent Quinkflow ink.",
        "rating": 4.5,
        "review_count": 11400,
        "local_image": "parker-vector-matte-black-pen.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Luxor Writing", "mrp": 450.0, "price": 360.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 450.0, "price": 380.0, "availability": "In Stock"},
            {"platform": "Croma", "seller": "Infiniti Retail", "mrp": 450.0, "price": 399.0, "availability": "In Stock"},
        ],
    },
    {
        "id": 98,
        "product_name": "Atomic Habits by James Clear (Bestselling Paperback)",
        "brand": "Penguin Books",
        "category": "Books & Stationery",
        "subcategory": "Books",
        "description": "An easy and proven way to build good habits and break bad ones. Global #1 bestseller with 15M+ copies sold.",
        "rating": 4.8,
        "review_count": 68400,
        "local_image": "atomic-habits-james-clear-paperback.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Cocoblu Retail", "mrp": 799.0, "price": 499.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "SuperComNet", "mrp": 799.0, "price": 520.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "BooksBazaar", "mrp": 1299.0, "price": 399.0, "availability": "In Stock"}, # Suspicious 69% off
        ],
    },
    {
        "id": 99,
        "product_name": "The Psychology of Money by Morgan Housel (Paperback)",
        "brand": "Jaico Publishing",
        "category": "Books & Stationery",
        "subcategory": "Books",
        "description": "Timeless lessons on wealth, greed, and happiness doing well with money through 19 short insightful stories.",
        "rating": 4.7,
        "review_count": 42100,
        "local_image": "psychology-of-money-morgan-housel.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Appario Retail", "mrp": 399.0, "price": 275.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 399.0, "price": 290.0, "availability": "In Stock"},
            {"platform": "Meesho", "seller": "BookLovers", "mrp": 799.0, "price": 240.0, "availability": "In Stock"}, # Suspicious 70% off
        ],
    },
    {
        "id": 100,
        "product_name": "Doodle Undated Daily Productivity Executive Hardbound Journal Planner",
        "brand": "Doodle",
        "category": "Books & Stationery",
        "subcategory": "Stationery",
        "description": "A5 premium vegan leather journal with gold foil stamping, habit tracker, and 80 GSM acid-free ruled pages.",
        "rating": 4.4,
        "review_count": 2800,
        "local_image": "doodle-undated-executive-planner.jpg",
        "listings": [
            {"platform": "Amazon", "seller": "Doodle Collection", "mrp": 895.0, "price": 549.0, "availability": "In Stock"},
            {"platform": "Flipkart", "seller": "RetailNet", "mrp": 895.0, "price": 580.0, "availability": "In Stock"},
            {"platform": "Myntra", "seller": "RetailNet", "mrp": 895.0, "price": 599.0, "availability": "In Stock"},
        ],
    },
]
