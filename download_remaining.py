import os
import shutil
import urllib.request

PRODUCTS_DIR = os.path.join(os.path.dirname(__file__), "frontend", "public", "products")
headers = {"User-Agent": "Mozilla/5.0"}

# Backup working URLs from Unsplash for any missing items
TARGETS = {
    "levis-511-slim-fit-jeans.jpg": "https://images.unsplash.com/photo-1541099649105-f69ad21f3246?w=600&auto=format&fit=crop&q=80",
    "loreal-hyaluronic-acid-serum.jpg": "https://images.unsplash.com/photo-1620916566398-39f1143ab7be?w=600&auto=format&fit=crop&q=80",
    "cetaphil-gentle-skin-cleanser.jpg": "https://images.unsplash.com/photo-1556228722-d0b71f3b25f4?w=600&auto=format&fit=crop&q=80",
    "prestige-electric-kettle.jpg": "https://images.unsplash.com/photo-1517668808822-9ebb02ae2a0e?w=600&auto=format&fit=crop&q=80",
    "nescafe-e-smart-coffee-maker.jpg": "https://images.unsplash.com/photo-1514432324607-a09d9b4aefdd?w=600&auto=format&fit=crop&q=80",
    "prestige-omega-deluxe-cookware-set.jpg": "https://images.unsplash.com/photo-1584990347449-3991fd36b044?w=600&auto=format&fit=crop&q=80",
    "hawkins-futura-non-stick-frying-pan.jpg": "https://images.unsplash.com/photo-1590794056226-79ef3a8147e1?w=600&auto=format&fit=crop&q=80",
    "wakefit-hollow-fiber-sleeping-pillows.jpg": "https://images.unsplash.com/photo-1584100936595-c0654b55a2e2?w=600&auto=format&fit=crop&q=80",
    "giva-925-sterling-silver-zircon-bracelet.jpg": "https://images.unsplash.com/photo-1535632066927-ab7c9ab60908?w=600&auto=format&fit=crop&q=80",
    "staedtler-triplus-fineliner-pens-set.jpg": "https://images.unsplash.com/photo-1583485088034-697b5bc54ccd?w=600&auto=format&fit=crop&q=80",
}

for name, url in TARGETS.items():
    path = os.path.join(PRODUCTS_DIR, name)
    if os.path.exists(path) and os.path.getsize(path) > 5000:
        continue
    try:
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=8) as r:
            data = r.read()
            with open(path, "wb") as f:
                f.write(data)
            print(f"[SUCCESS] {name} ({len(data)} bytes)")
    except Exception as e:
        print(f"[RETRY NEEDED] {name}: {e}")
