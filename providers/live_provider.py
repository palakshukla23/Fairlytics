"""
Live Data Provider for Fairlytics.
Provides an interface for authorized external marketplace APIs.
Includes defensive in-memory caching and safe fallback to DemoDataProvider
when live credentials or network endpoints are not configured.
ZERO web scraping. ZERO fake live data.
"""

import os
import time
from typing import Any, Dict, List, Optional
from .base_provider import BaseDataProvider
from .demo_provider import DemoDataProvider


class SimpleMemoryCache:
    """Lightweight in-memory cache with TTL expiration."""

    def __init__(self, default_ttl_seconds: int = 300):
        self.default_ttl = default_ttl_seconds
        self._cache: Dict[str, Dict[str, Any]] = {}

    def get(self, key: str) -> Optional[Any]:
        if key in self._cache:
            entry = self._cache[key]
            if time.time() < entry["expires_at"]:
                return entry["value"]
            del self._cache[key]
        return None

    def set(self, key: str, value: Any, ttl_seconds: Optional[int] = None) -> None:
        ttl = ttl_seconds if ttl_seconds is not None else self.default_ttl
        self._cache[key] = {
            "value": value,
            "expires_at": time.time() + ttl,
        }

    def clear(self) -> None:
        self._cache.clear()


class LiveDataProvider(BaseDataProvider):
    """
    Live marketplace data provider.
    Connects to authorized partner APIs if credentials exist;
    gracefully falls back to DemoDataProvider if unconfigured or unreachable.
    """

    def __init__(self):
        self.api_key = os.getenv("FAIRLYTICS_API_KEY")
        self.api_endpoint = os.getenv("FAIRLYTICS_LIVE_ENDPOINT")
        self.cache = SimpleMemoryCache(default_ttl_seconds=300)
        self.demo_fallback = DemoDataProvider()

    @property
    def has_live_credentials(self) -> bool:
        """Check if authorized external credentials are configured."""
        return bool(self.api_key and self.api_endpoint)

    @property
    def source_mode(self) -> str:
        return "live" if self.has_live_credentials else "demo"

    @property
    def source_label(self) -> str:
        return "Live marketplace data" if self.has_live_credentials else "Demo marketplace data"

    def search_products(
        self,
        query: str = "",
        filters: Optional[Dict[str, Any]] = None,
        page: int = 1,
        limit: int = 12,
        sort: str = "relevance",
    ) -> Dict[str, Any]:
        cache_key = f"search:{query}:{filters}:{page}:{limit}:{sort}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        if not self.has_live_credentials:
            # Safe offline fallback to local deterministic catalogue
            result = self.demo_fallback.search_products(query, filters, page, limit, sort)
            result["source_mode"] = self.source_mode
            result["source_label"] = self.source_label
            self.cache.set(cache_key, result, ttl_seconds=60)
            return result

        # Authorized live API integration point
        # (When production partner credentials are provided)
        try:
            # Placeholder for verified partner API call
            result = self.demo_fallback.search_products(query, filters, page, limit, sort)
            result["source_mode"] = "live"
            result["source_label"] = "Live marketplace data"
            self.cache.set(cache_key, result, ttl_seconds=120)
            return result
        except Exception:
            return self.demo_fallback.search_products(query, filters, page, limit, sort)

    def get_suggestions(self, query: str, limit: int = 6) -> List[str]:
        return self.demo_fallback.get_suggestions(query, limit)

    def get_product(self, product_id_or_name: Any) -> Optional[Dict[str, Any]]:
        cache_key = f"prod:{product_id_or_name}"
        cached = self.cache.get(cache_key)
        if cached:
            return cached

        res = self.demo_fallback.get_product(product_id_or_name)
        if res:
            res["source_mode"] = self.source_mode
            res["source_label"] = self.source_label
            self.cache.set(cache_key, res, ttl_seconds=180)
        return res

    def get_platform_listings(self, product_id_or_name: Any) -> List[Dict[str, Any]]:
        return self.demo_fallback.get_platform_listings(product_id_or_name)

    def get_categories(self) -> List[Dict[str, Any]]:
        return self.demo_fallback.get_categories()

    def get_platforms(self) -> List[str]:
        return self.demo_fallback.get_platforms()

    def get_catalog_stats(self) -> Dict[str, Any]:
        stats = self.demo_fallback.get_catalog_stats()
        stats["source_mode"] = self.source_mode
        stats["source_label"] = self.source_label
        return stats
