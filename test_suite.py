"""
Comprehensive 22-test automated verification suite for Fairlytics Backend.
Tests authentication, cookies, search, filters, pagination, autocomplete,
detail view, platform comparison, discount validation, best genuine deals,
suspicious fallbacks, dashboard metrics, and defensive error handling.
"""

import http.cookiejar
import json
import urllib.parse
import urllib.request

BASE_URL = "http://127.0.0.1:5000"

# Setup cookie jar to test HTTP session cookies
cj = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(cj))


def api_req(method: str, path: str, data=None):
    url = f"{BASE_URL}{path}"
    headers = {"Content-Type": "application/json"}
    body = json.dumps(data).encode("utf-8") if data else None
    req = urllib.request.Request(url, data=body, headers=headers, method=method)
    try:
        with opener.open(req) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body_text = e.read().decode("utf-8")
        try:
            return e.code, json.loads(body_text)
        except Exception:
            return e.code, {"raw": body_text}


def run_all_tests():
    print("=" * 60)
    print("RUNNING FAIRLYTICS 22-POINT TEST SUITE")
    print("=" * 60)
    passed = 0
    total = 22

    # Test 1: User Registration
    username = f"testuser_{int(urllib.request.time.time())}"
    status, data = api_req("POST", "/api/auth/register", {
        "username": username,
        "password": "Password123!",
        "confirm_password": "Password123!"
    })
    assert status == 201 and data.get("user"), f"T1 Failed: {status}, {data}"
    print("[PASS] Test 1: User Registration")
    passed += 1

    # Test 2: User Login
    status, data = api_req("POST", "/api/auth/login", {
        "username": username,
        "password": "Password123!"
    })
    assert status == 200 and data.get("user"), f"T2 Failed: {status}, {data}"
    print("[PASS] Test 2: User Login")
    passed += 1

    # Test 3: Session Cookie verification
    cookie_names = [c.name for c in cj]
    assert "session" in cookie_names, f"T3 Failed: session cookie missing in {cookie_names}"
    print("[PASS] Test 3: Session Cookie Received & Handled")
    passed += 1

    # Test 4: Current User Session (/api/auth/me)
    status, data = api_req("GET", "/api/auth/me")
    assert status == 200 and data.get("authenticated") is True and data["user"]["username"] == username
    print("[PASS] Test 4: /api/auth/me Authenticated Session")
    passed += 1

    # Test 5: Logout
    status, data = api_req("POST", "/api/auth/logout")
    assert status == 200 and data.get("authenticated") is False
    status_me, data_me = api_req("GET", "/api/auth/me")
    assert data_me.get("authenticated") is False
    print("[PASS] Test 5: User Logout & Session Cleared")
    passed += 1

    # Re-login for remaining authenticated tests
    api_req("POST", "/api/auth/login", {"username": username, "password": "Password123!"})

    # Test 6: Product Listing (/api/products)
    status, data = api_req("GET", "/api/products")
    assert status == 200 and len(data.get("products", [])) >= 100
    assert len(data.get("featured", [])) == 4
    print(f"[PASS] Test 6: Product Listing ({len(data['products'])} products, 4 featured)")
    passed += 1

    # Test 7: Product Search (/api/search?q=lipstick)
    status, data = api_req("GET", "/api/search?q=lipstick")
    assert status == 200 and data.get("total", 0) > 0
    print(f"[PASS] Test 7: Product Search 'lipstick' found {data['total']} results")
    passed += 1

    # Test 8: Search Pagination
    status, data = api_req("GET", "/api/search?q=lipstick&page=2&limit=4")
    assert status == 200 and data.get("page") == 2 and len(data.get("products", [])) <= 4
    print(f"[PASS] Test 8: Search Pagination (Page 2, limit 4 returned {len(data['products'])} items)")
    passed += 1

    # Test 9: Search Filtering by Category & Platform
    status, data = api_req("GET", "/api/search?category=Beauty&platform=Nykaa")
    assert status == 200 and data.get("total", 0) > 0
    for p in data["products"]:
        assert p["category"].lower() in ["beauty", "makeup"] or p.get("subcategory", "").lower() in ["beauty", "makeup"]
        assert any(l["platform"].lower() == "nykaa" for l in p["listings"])
    print(f"[PASS] Test 9: Search Filtering (Beauty + Nykaa: {data['total']} results verified)")
    passed += 1

    # Test 10: Autocomplete Suggestions
    status, data = api_req("GET", "/api/search/suggestions?q=may&limit=5")
    assert status == 200 and len(data.get("suggestions", [])) > 0
    assert any("maybelline" in s.lower() for s in data["suggestions"])
    print(f"[PASS] Test 10: Autocomplete suggestions for 'may': {data['suggestions'][:3]}")
    passed += 1

    # Test 11: Product Detail Page endpoint
    status, data = api_req("GET", "/api/products/1")
    assert status == 200 and data.get("product") and data["product"]["id"] == 1
    p = data["product"]
    assert "Sony" in p["product_name"] or "Maybelline" in p["product_name"]
    print(f"[PASS] Test 11: Product Detail endpoint for ID 1: {p['product_name'][:40]}...")
    passed += 1

    # Test 12: Platform Listings endpoint
    status, data = api_req("GET", "/api/products/1/listings")
    assert status == 200 and len(data.get("listings", [])) >= 4
    print(f"[PASS] Test 12: Platform listings retrieved ({len(data['listings'])} platforms)")
    passed += 1

    # Test 13: Discount Validation Calculation
    import engine
    val = engine.validate_discount(1000.0, 600.0)
    assert val["verdict"] == "Genuine" and val["discount_pct"] == 40.0
    print("[PASS] Test 13: Fairlytics Discount Validation logic (40% discount = Genuine)")
    passed += 1

    # Test 14: Genuine Listing Identification
    val_gen = engine.validate_discount(650.0, 374.0)
    assert val_gen["verdict"] == "Genuine"
    print("[PASS] Test 14: Genuine Listing recognized correctly")
    passed += 1

    # Test 15: Suspicious Listing Identification (Inflated MRP / Extreme discount)
    val_susp = engine.validate_discount(2995.0, 379.0)  # Zaveri pearls inflated
    assert val_susp["verdict"] == "Suspicious"
    print("[PASS] Test 15: Suspicious Inflated MRP recognized (87.3% off = Suspicious)")
    passed += 1

    # Test 16: Best Genuine Deal Logic
    status, data = api_req("GET", "/api/products/1")
    prod = data["product"]
    assert prod["best_deal"]["is_genuine_deal"] is True
    assert prod["best_deal"]["verdict"] == "Genuine"
    assert prod["best_deal"]["badge_label"] == "Best Genuine Deal"
    print(f"[PASS] Test 16: Best Genuine Deal selected: {prod['best_deal']['platform']} at INR {prod['best_deal']['price']}")
    passed += 1

    # Test 17: No Genuine Listing Fallback
    # Sukkhi gold necklace (all listings suspicious)
    status, data = api_req("GET", "/api/products/90")
    prod_jewel = data["product"]
    assert prod_jewel["best_deal"]["is_genuine_deal"] is False
    assert prod_jewel["best_deal"]["badge_label"] == "Lowest Price — Not Verified Genuine"
    print(f"[PASS] Test 17: Fallback for all-suspicious listings labeled correctly: '{prod_jewel['best_deal']['badge_label']}'")
    passed += 1

    # Test 18: Dashboard Metrics
    status, data = api_req("GET", "/api/dashboard")
    assert status == 200 and data.get("stats")
    stats = data["stats"]
    assert stats["total_products"] >= 100
    assert stats["total_listings"] > 300
    assert stats["genuine_count"] > 0
    assert stats["suspicious_count"] > 0
    print(f"[PASS] Test 18: Dashboard API (Products: {stats['total_products']}, Listings: {stats['total_listings']}, Genuine: {stats['genuine_count']}, Suspicious: {stats['suspicious_count']})")
    passed += 1

    # Test 19: Invalid Product ID Handling (Defensive 404)
    status, data = api_req("GET", "/api/products/999999")
    assert status == 404 and data.get("error") and data["error"]["code"] == "PRODUCT_NOT_FOUND"
    print("[PASS] Test 19: Invalid Product ID returns structured 404 PRODUCT_NOT_FOUND")
    passed += 1

    # Test 20: Invalid Search Query Parameters (Defensive 200 with sanitized fallback)
    status, data = api_req("GET", "/api/search?page=-5&limit=invalid&min_price=notanumber")
    assert status == 200 and data.get("page") == 1 and data.get("limit") == 12
    print("[PASS] Test 20: Defensive input sanitization on malformed query params")
    passed += 1

    # Test 21: Empty Search Results Handling
    status, data = api_req("GET", "/api/search?q=xyzxyzxyz9999nonexistent")
    assert status == 200 and data.get("total") == 0 and len(data.get("products", [])) == 0
    print("[PASS] Test 21: Empty search results return clean empty list (total: 0)")
    passed += 1

    # Test 22: API Error Handling (POST /api/compare without product name)
    status, data = api_req("POST", "/api/compare", {})
    assert status == 400 and data.get("error") and data["error"]["code"] == "INVALID_INPUT"
    print("[PASS] Test 22: Structured API error handling on bad request")
    passed += 1

    print("=" * 60)
    print(f"ALL {passed}/{total} TESTS PASSED SUCCESSFULLY!")
    print("=" * 60)


if __name__ == "__main__":
    run_all_tests()
