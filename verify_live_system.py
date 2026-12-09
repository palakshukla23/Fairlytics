import urllib.request
import json

def check(url):
    try:
        req = urllib.request.urlopen(url)
        content_type = req.headers.get('Content-Type')
        data = req.read()
        print(f"[OK] {url} -> {req.status} ({content_type}, {len(data)} bytes)")
        return True, data
    except Exception as e:
        print(f"[FAIL] {url} -> {e}")
        return False, None

print("=== 1. Checking Vite Dev Server & Static Product Assets ===")
check("http://localhost:5173/")
check("http://localhost:5173/products/sony-wh-ch520.jpg")
check("http://localhost:5173/products/apple-iphone-15.jpg")
check("http://localhost:5173/products/philips-digital-air-fryer.jpg")
check("http://localhost:5173/products/allen-solly-formal-shirt.jpg")
check("http://localhost:5173/products/anouk-embroidered-kurta-set.jpg")

print("\n=== 2. Checking Flask Backend APIs ===")
ok, p1_data = check("http://127.0.0.1:5000/api/products/1")
if ok:
    p1 = json.loads(p1_data.decode("utf-8"))["product"]
    print(f"   Product #1: {p1['product_name']} ({p1['category']})")
    print(f"   Image: {p1['local_image']}")
    print(f"   Best Deal: {p1['best_deal']['platform']} @ INR {p1['best_deal']['price']} ({p1['best_deal']['verdict']})")

ok, search_data = check("http://127.0.0.1:5000/api/search?q=Sony+headphones")
if ok:
    s = json.loads(search_data.decode("utf-8"))
    print(f"   Search 'Sony headphones': {s['total']} result(s) found.")
    for prod in s["products"]:
        print(f"     - {prod['product_name']} -> {prod['local_image']}")

ok, s_air = check("http://127.0.0.1:5000/api/search?q=Air+fryer")
if ok:
    s = json.loads(s_air.decode("utf-8"))
    print(f"   Search 'Air fryer': {s['total']} result(s) found.")
    for prod in s["products"]:
        print(f"     - {prod['product_name']} -> {prod['local_image']}")

ok, s_kurta = check("http://127.0.0.1:5000/api/search?q=kurta")
if ok:
    s = json.loads(s_kurta.decode("utf-8"))
    print(f"   Search 'kurta': {s['total']} result(s) found.")
    for prod in s["products"]:
        print(f"     - {prod['product_name']} -> {prod['local_image']}")
