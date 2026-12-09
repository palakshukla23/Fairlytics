"""
Automated downloader for authentic, high-quality product images for Fairlytics.
Saves all images locally to frontend/public/products/ so there is ZERO runtime remote dependency.
"""

import os
import time
import urllib.request

PRODUCTS_DIR = os.path.join(os.path.dirname(__file__), "frontend", "public", "products")
os.makedirs(PRODUCTS_DIR, exist_ok=True)

# Curated list of high-quality, studio-lit Unsplash/public direct product photos
# matching the exact product item specifications.
IMAGE_URLS = {
    # --- ELECTRONICS / AUDIO / PHONES / LAPTOPS / GAMING ---
    "sony-wh-ch520.jpg": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600&auto=format&fit=crop&q=80", # Sony / Black over-ear headphones
    "boat-rockerz-450.jpg": "https://images.unsplash.com/photo-1546435770-a3e426bf472b?w=600&auto=format&fit=crop&q=80", # Sleek wireless on-ear headphones
    "jbl-tune-510bt.jpg": "https://images.unsplash.com/photo-1484704849700-f032a568e944?w=600&auto=format&fit=crop&q=80", # Modern wireless headphones
    "apple-airpods-pro-2.jpg": "https://images.unsplash.com/photo-1600294037681-c80b4cb5b434?w=600&auto=format&fit=crop&q=80", # AirPods Pro with charging case
    "samsung-galaxy-buds-2-pro.jpg": "https://images.unsplash.com/photo-1590658268037-6bf12165a8df?w=600&auto=format&fit=crop&q=80", # Wireless earbuds in case
    "sony-srs-xb13.jpg": "https://images.unsplash.com/photo-1545454675-3531b543be5d?w=600&auto=format&fit=crop&q=80", # Compact Bluetooth speaker
    "jbl-flip-6.jpg": "https://images.unsplash.com/photo-1608043152269-423dbba4e7e1?w=600&auto=format&fit=crop&q=80", # Cylindrical portable speaker
    "hyperx-cloud-stinger-2.jpg": "https://images.unsplash.com/photo-1599669454699-248893623440?w=600&auto=format&fit=crop&q=80", # Gaming headset with mic
    "apple-iphone-15.jpg": "https://images.unsplash.com/photo-1510557880182-3d4d3cba35a5?w=600&auto=format&fit=crop&q=80", # iPhone smartphone
    "samsung-galaxy-s24.jpg": "https://images.unsplash.com/photo-1610945415295-d9bbf067e59c?w=600&auto=format&fit=crop&q=80", # Samsung Galaxy smartphone
    "oneplus-12r.jpg": "https://images.unsplash.com/photo-1592750475338-74b7b21085ab?w=600&auto=format&fit=crop&q=80", # Modern sleek smartphone
    "google-pixel-8.jpg": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?w=600&auto=format&fit=crop&q=80", # Google Pixel phone
    "redmi-note-13-pro.jpg": "https://images.unsplash.com/photo-1567581935884-3349723552ca?w=600&auto=format&fit=crop&q=80", # Android phone
    "realme-12-pro-plus.jpg": "https://images.unsplash.com/photo-1574944985070-8f3ebc6b79d2?w=600&auto=format&fit=crop&q=80", # Curved blue smartphone
    "hp-pavilion-15.jpg": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?w=600&auto=format&fit=crop&q=80", # Modern silver laptop
    "lenovo-ideapad-slim-3.jpg": "https://images.unsplash.com/photo-1588872657578-7efd1f1555ed?w=600&auto=format&fit=crop&q=80", # Slim grey laptop
    "dell-inspiron-3520.jpg": "https://images.unsplash.com/photo-1593642632823-8f785ba67e45?w=600&auto=format&fit=crop&q=80", # Dell laptop workspace
    "asus-vivobook-15.jpg": "https://images.unsplash.com/photo-1525547719571-a2d4ac8945e2?w=600&auto=format&fit=crop&q=80", # Sleek productivity laptop
    "acer-aspire-lite.jpg": "https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=600&auto=format&fit=crop&q=80", # Portable notebook laptop
    "apple-watch-se.jpg": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600&auto=format&fit=crop&q=80", # Apple Watch smartwatch
    "samsung-galaxy-watch-6.jpg": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600&auto=format&fit=crop&q=80", # Modern round smartwatch
    "noise-colorfit-pulse-2.jpg": "https://images.unsplash.com/photo-1579586337278-3befd40fd17a?w=600&auto=format&fit=crop&q=80", # Square fitness smartwatch
    "boat-wave-call-2.jpg": "https://images.unsplash.com/photo-1509741102003-ca64bfe5f069?w=600&auto=format&fit=crop&q=80", # Touchscreen smartwatch
    "logitech-mx-master-3s.jpg": "https://images.unsplash.com/photo-1615663245857-ac93bb7c39e7?w=600&auto=format&fit=crop&q=80", # Ergonomic wireless mouse
    "logitech-k380-keyboard.jpg": "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600&auto=format&fit=crop&q=80", # Wireless desktop keyboard
    "redragon-k552-mechanical-keyboard.jpg": "https://images.unsplash.com/photo-1511467687858-23d96c32e4ae?w=600&auto=format&fit=crop&q=80", # Backlit mechanical gaming keyboard
    "sony-dualsense-ps5-controller.jpg": "https://images.unsplash.com/photo-1600080972464-8e5f35f63d08?w=600&auto=format&fit=crop&q=80", # PlayStation controller
    "sandisk-1tb-extreme-portable-ssd.jpg": "https://images.unsplash.com/photo-1597872200969-2b65d56bd16b?w=600&auto=format&fit=crop&q=80", # Compact external SSD
    "anker-20000mah-power-bank.jpg": "https://images.unsplash.com/photo-1609091839311-d5365f9ff1c5?w=600&auto=format&fit=crop&q=80", # Portable fast power bank

    # --- FASHION / FOOTWEAR / BAGS ---
    "allen-solly-formal-shirt.jpg": "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?w=600&auto=format&fit=crop&q=80", # Folded men's formal dress shirt
    "levis-511-slim-fit-jeans.jpg": "https://images.unsplash.com/photo-1542272604-780c96856592?w=600&auto=format&fit=crop&q=80", # Blue denim jeans
    "nike-air-max-sc-sneakers.jpg": "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600&auto=format&fit=crop&q=80", # Red & white athletic sneaker
    "puma-smash-v2-leather-sneakers.jpg": "https://images.unsplash.com/photo-1608231387042-66d1773070a5?w=600&auto=format&fit=crop&q=80", # White leather casual sneaker
    "adidas-grand-court-sneakers.jpg": "https://images.unsplash.com/photo-1518002171953-a080ee817e1f?w=600&auto=format&fit=crop&q=80", # Classic 3-stripe sneakers
    "campus-north-running-shoes.jpg": "https://images.unsplash.com/photo-1584735935682-2f2b69dff9d2?w=600&auto=format&fit=crop&q=80", # Sporty running shoes
    "anouk-embroidered-kurta-set.jpg": "https://images.unsplash.com/photo-1610030469983-98e550d6193c?w=600&auto=format&fit=crop&q=80", # Elegant traditional Indian kurta ethnic dress
    "w-for-woman-printed-kurta.jpg": "https://images.unsplash.com/photo-1583391733956-3750e0ff4e8b?w=600&auto=format&fit=crop&q=80", # Indian ethnic kurti
    "hm-tiered-floral-summer-dress.jpg": "https://images.unsplash.com/photo-1572804013309-59a88b7e92f1?w=600&auto=format&fit=crop&q=80", # Floral women's summer dress
    "zara-linen-blend-casual-shirt.jpg": "https://images.unsplash.com/photo-1596755094514-f87e34085b2c?w=600&auto=format&fit=crop&q=80", # Casual summer linen button shirt
    "us-polo-assn-pique-polo.jpg": "https://images.unsplash.com/photo-1586363104862-3a5e2ab60d99?w=600&auto=format&fit=crop&q=80", # Classic cotton polo shirt
    "roadster-crew-neck-tshirt.jpg": "https://images.unsplash.com/photo-1521572267360-ee0c2909d518?w=600&auto=format&fit=crop&q=80", # Casual cotton crew-neck t-shirt
    "forever-21-crop-top.jpg": "https://images.unsplash.com/photo-1503342217505-b0a15ec3261c?w=600&auto=format&fit=crop&q=80", # Women's casual knit top
    "marks-spencer-cotton-chinos.jpg": "https://images.unsplash.com/photo-1473966968600-fa801b869a1a?w=600&auto=format&fit=crop&q=80", # Khaki beige chinos trousers
    "lavie-betula-women-handbag.jpg": "https://images.unsplash.com/photo-1584917865442-de89df76afd3?w=600&auto=format&fit=crop&q=80", # Brown leather structured handbag
    "caprese-satchel-handbag.jpg": "https://images.unsplash.com/photo-1590874103328-eac38a683ce7?w=600&auto=format&fit=crop&q=80", # Chic top-handle satchel bag
    "wildhorn-leather-wallet.jpg": "https://images.unsplash.com/photo-1627123424574-724758594e93?w=600&auto=format&fit=crop&q=80", # Brown leather bifold wallet
    "safari-seeker-laptop-backpack.jpg": "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600&auto=format&fit=crop&q=80", # Modern laptop backpack

    # --- BEAUTY / SKINCARE / HAIRCARE ---
    "maybelline-fit-me-foundation.jpg": "https://images.unsplash.com/photo-1631729371254-42c2892f0e6e?w=600&auto=format&fit=crop&q=80", # Liquid foundation bottle
    "maybelline-colossal-mascara.jpg": "https://images.unsplash.com/photo-1512496015851-a90fb38ba796?w=600&auto=format&fit=crop&q=80", # Mascara tube & wand
    "lakme-eyeconic-eyeliner.jpg": "https://images.unsplash.com/photo-1596462502278-27bfdc403348?w=600&auto=format&fit=crop&q=80", # Liquid eyeliner cosmetics
    "minimalist-10-vitamin-c-serum.jpg": "https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=600&auto=format&fit=crop&q=80", # Amber glass dropper skincare serum
    "loreal-hyaluronic-acid-serum.jpg": "https://images.unsplash.com/photo-1608248597359-2503a429188e?w=600&auto=format&fit=crop&q=80", # Hydrating face serum dropper
    "the-derma-co-10-niacinamide.jpg": "https://images.unsplash.com/photo-1601049541289-9b1b7bbbfe19?w=600&auto=format&fit=crop&q=80", # Minimalist cosmetic bottle
    "aqualogica-glow-dewy-sunscreen.jpg": "https://images.unsplash.com/photo-1556228720-195a672e8a03?w=600&auto=format&fit=crop&q=80", # Sunscreen tube lotion
    "dot-and-key-ceramides-moisturizer.jpg": "https://images.unsplash.com/photo-1570197788417-0e82375c9371?w=600&auto=format&fit=crop&q=80", # Face moisturizer cream jar
    "cetaphil-gentle-skin-cleanser.jpg": "https://images.unsplash.com/photo-1556228722-d0b71f3b25f4?w=600&auto=format&fit=crop&q=80", # Gentle foaming cleanser pump bottle
    "garnier-micellar-cleansing-water.jpg": "https://images.unsplash.com/photo-1617897903246-719242758050?w=600&auto=format&fit=crop&q=80", # Clear micellar cleansing water bottle
    "loreal-extraordinary-oil-hair-serum.jpg": "https://images.unsplash.com/photo-1535585209827-a15fcdbc4c2d?w=600&auto=format&fit=crop&q=80", # Hair serum pump bottle
    "tresemme-keratin-smooth-hair-mask.jpg": "https://images.unsplash.com/photo-1608248543803-ba4f8c70ae0b?w=600&auto=format&fit=crop&q=80", # Hair treatment mask tub
    "bare-anatomy-anti-dandruff-shampoo.jpg": "https://images.unsplash.com/photo-1585232351009-aa87416fca90?w=600&auto=format&fit=crop&q=80", # Shampoo bottle
    "nivea-nourishing-body-milk.jpg": "https://images.unsplash.com/photo-1571781926291-c477ebfd024b?w=600&auto=format&fit=crop&q=80", # Body lotion bottle

    # --- HOME & KITCHEN ---
    "philips-digital-air-fryer.jpg": "https://images.unsplash.com/photo-1585659722983-3a675dabf23d?w=600&auto=format&fit=crop&q=80", # Modern digital air fryer appliance
    "prestige-electric-kettle.jpg": "https://images.unsplash.com/photo-1594213114663-ddf4f24cf710?w=600&auto=format&fit=crop&q=80", # Stainless steel electric kettle
    "bajaj-rex-mixer-grinder.jpg": "https://images.unsplash.com/photo-1570222094114-d054a817e56b?w=600&auto=format&fit=crop&q=80", # Electric kitchen blender / food processor
    "nescafe-e-smart-coffee-maker.jpg": "https://images.unsplash.com/photo-1517668808822-9ebb02ae2a0e?w=600&auto=format&fit=crop&q=80", # Modern countertop espresso coffee machine
    "prestige-omega-deluxe-cookware-set.jpg": "https://images.unsplash.com/photo-1584990347449-3991fd36b044?w=600&auto=format&fit=crop&q=80", # Non-stick frying pan & pot cookware set
    "hawkins-futura-non-stick-frying-pan.jpg": "https://images.unsplash.com/photo-1583778176476-4a8b04a64771?w=600&auto=format&fit=crop&q=80", # Cast non-stick frying pan
    "milton-thermosteel-water-bottle.jpg": "https://images.unsplash.com/photo-1602143407151-7111542de6e8?w=600&auto=format&fit=crop&q=80", # Stainless steel insulated flask bottle
    "cello-checkers-plastic-container-set.jpg": "https://images.unsplash.com/photo-1614088685112-0a760b71a3c8?w=600&auto=format&fit=crop&q=80", # Kitchen food storage jars set
    "bombay-dyeing-cotton-double-bedsheet.jpg": "https://images.unsplash.com/photo-1584100936595-c0654b55a2e2?w=600&auto=format&fit=crop&q=80", # Crisp folded cotton bedsheet linen
    "wakefit-hollow-fiber-sleeping-pillows.jpg": "https://images.unsplash.com/photo-1584100936780-60b6d2e67f70?w=600&auto=format&fit=crop&q=80", # Pair of plush white sleeping bed pillows
    "wipro-garnet-10w-led-table-lamp.jpg": "https://images.unsplash.com/photo-1507473885765-e6ed057f782c?w=600&auto=format&fit=crop&q=80", # Minimalist LED desk study lamp
    "saf-wood-craft-wall-art-decor.jpg": "https://images.unsplash.com/photo-1513519245088-0e12902e5a38?w=600&auto=format&fit=crop&q=80", # Floating wooden geometric wall decor
    "kuber-industries-wardrobe-organizer.jpg": "https://images.unsplash.com/photo-1584992236310-6edddc08acff?w=600&auto=format&fit=crop&q=80", # Fabric closet clothes organizer box
    "urban-space-linen-cushion-covers.jpg": "https://images.unsplash.com/photo-1579656381226-5fc0f0100c3b?w=600&auto=format&fit=crop&q=80", # Decorative throw pillows on sofa
    "pigeon-sheen-induction-cooktop.jpg": "https://images.unsplash.com/photo-1544233726-9f1d2b27be8b?w=600&auto=format&fit=crop&q=80", # Glass induction cooktop stove
    "kent-instant-egg-boiler.jpg": "https://images.unsplash.com/photo-1509440159596-0249088772ff?w=600&auto=format&fit=crop&q=80", # Compact kitchen appliance

    # --- SPORTS & TRAVEL ---
    "boldfit-yoga-mat-anti-skid.jpg": "https://images.unsplash.com/photo-1601925260368-ae2f83cf8b7f?w=600&auto=format&fit=crop&q=80", # Rolled exercise fitness yoga mat
    "kore-hex-pvc-dumbbells-set.jpg": "https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?w=600&auto=format&fit=crop&q=80", # Pair of black gym dumbbells
    "burnlab-resistance-loop-bands.jpg": "https://images.unsplash.com/photo-1598289431512-b97b0917affc?w=600&auto=format&fit=crop&q=80", # Fitness resistance bands
    "nivia-storm-football.jpg": "https://images.unsplash.com/photo-1614632537423-1e6c2e7e0aab?w=600&auto=format&fit=crop&q=80", # Classic black & white soccer football
    "yonex-zr-100-light-badminton-racket.jpg": "https://images.unsplash.com/photo-1626224583764-f87db24ac4ea?w=600&auto=format&fit=crop&q=80", # Badminton racket with shuttlecock
    "mrf-genius-grand-edition-cricket-bat.jpg": "https://images.unsplash.com/photo-1531415074968-036ba1b575da?w=600&auto=format&fit=crop&q=80", # Wooden cricket bat & ball
    "american-tourister-ivy-cabin-luggage.jpg": "https://images.unsplash.com/photo-1565026057447-bc90a3dceb87?w=600&auto=format&fit=crop&q=80", # Hardside rolling cabin luggage suitcase
    "safari-thorium-check-in-suitcase.jpg": "https://images.unsplash.com/photo-1581553680321-4fffae59fccd?w=600&auto=format&fit=crop&q=80", # Travel trolley suitcase
    "f-gear-military-travel-backpack.jpg": "https://images.unsplash.com/photo-1622560480605-d83c853bc5c3?w=600&auto=format&fit=crop&q=80", # Large outdoor hiking travel rucksack
    "targus-memory-foam-neck-pillow.jpg": "https://images.unsplash.com/photo-1584100936595-c0654b55a2e2?w=600&auto=format&fit=crop&q=80", # Ergonomic travel neck pillow

    # --- JEWELLERY & WATCHES ---
    "titan-neo-analog-mens-watch.jpg": "https://images.unsplash.com/photo-1524805444758-089113d48a6d?w=600&auto=format&fit=crop&q=80", # Luxury analog men's watch
    "fastrack-reflex-play-smartwatch.jpg": "https://images.unsplash.com/photo-1508685096489-7aacd43bd3b1?w=600&auto=format&fit=crop&q=80", # Sporty wrist smartwatch
    "giva-925-sterling-silver-zircon-bracelet.jpg": "https://images.unsplash.com/photo-1611591475155-42e9fba5ce55?w=600&auto=format&fit=crop&q=80", # Sparkling sterling silver zircon tennis bracelet
    "fossil-grant-chronograph-mens-watch.jpg": "https://images.unsplash.com/photo-1522335789203-aabd1fc54bc9?w=600&auto=format&fit=crop&q=80", # Chronograph leather strap wrist watch

    # --- BOOKS & STATIONERY ---
    "classmate-pulse-spiral-notebooks-pack.jpg": "https://images.unsplash.com/photo-1531346878377-a5be20888e57?w=600&auto=format&fit=crop&q=80", # Spiral bound paper notebook
    "parker-vector-matte-black-pen.jpg": "https://images.unsplash.com/photo-1583485088034-697b5bc54ccd?w=600&auto=format&fit=crop&q=80", # Luxury metal fountain / rollerball pen
    "atomic-habits-james-clear-paperback.jpg": "https://images.unsplash.com/photo-1544716278-ca5e3f4abd8c?w=600&auto=format&fit=crop&q=80", # Best-selling paperback book on wooden table
    "psychology-of-money-morgan-housel.jpg": "https://images.unsplash.com/photo-1512820790803-83ca734da794?w=600&auto=format&fit=crop&q=80", # Financial hardcover book
    "doodle-undated-executive-planner.jpg": "https://images.unsplash.com/photo-1506784983877-45594efa4cbe?w=600&auto=format&fit=crop&q=80", # Leatherbound daily organizer journal
    "staedtler-triplus-fineliner-pens-set.jpg": "https://images.unsplash.com/photo-1585336261026-41ff36087d90?w=600&auto=format&fit=crop&q=80", # Set of colorful fineliner drawing pens
}


def download_all_images():
    print(f"Beginning download of {len(IMAGE_URLS)} specific product images...")
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}

    success = 0
    skipped = 0
    failed = 0

    for filename, url in IMAGE_URLS.items():
        filepath = os.path.join(PRODUCTS_DIR, filename)
        # Skip if already exists and size > 5KB
        if os.path.exists(filepath) and os.path.getsize(filepath) > 5000:
            skipped += 1
            continue

        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=10) as resp:
                data = resp.read()
                if len(data) > 5000:
                    with open(filepath, "wb") as f:
                        f.write(data)
                    success += 1
                    print(f"  [OK] Downloaded: {filename} ({len(data)} bytes)")
                else:
                    print(f"  [WARN] Tiny response for {filename}")
                    failed += 1
            time.sleep(0.1) # Be gentle
        except Exception as e:
            print(f"  [FAIL] Error downloading {filename}: {e}")
            failed += 1

    print(f"\nDownload summary: {success} downloaded, {skipped} existing skipped, {failed} failed.")
    print(f"Total files in {PRODUCTS_DIR}: {len(os.listdir(PRODUCTS_DIR))}")


if __name__ == "__main__":
    download_all_images()
