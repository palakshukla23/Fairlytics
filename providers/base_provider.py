"""
Base Data Provider Interface for Fairlytics.
Defines contracts for product search, catalogue lookup, platform listings, and metadata.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional


class BaseDataProvider(ABC):
    """
    Abstract interface for marketplace data providers.
    Both DemoDataProvider and LiveDataProvider implement this interface.
    """

    @property
    @abstractmethod
    def source_mode(self) -> str:
        """Return the provider mode, e.g. 'demo' or 'live'."""
        pass

    @property
    @abstractmethod
    def source_label(self) -> str:
        """Return a human-readable badge label, e.g. 'Demo marketplace data'."""
        pass

    @abstractmethod
    def search_products(
        self,
        query: str = "",
        filters: Optional[Dict[str, Any]] = None,
        page: int = 1,
        limit: int = 12,
        sort: str = "relevance",
    ) -> Dict[str, Any]:
        """
        Execute product search with multi-attribute filtering, sorting, and pagination.
        Returns:
            {
                "products": List[Dict[str, Any]],
                "total": int,
                "page": int,
                "limit": int,
                "total_pages": int,
                "filters_applied": Dict[str, Any],
                "source_mode": str,
                "source_label": str
            }
        """
        pass

    @abstractmethod
    def get_suggestions(self, query: str, limit: int = 6) -> List[str]:
        """
        Get fast autocomplete search query suggestions matching query prefix.
        """
        pass

    @abstractmethod
    def get_product(self, product_id_or_name: Any) -> Optional[Dict[str, Any]]:
        """
        Retrieve single product details along with evaluated cross-platform listings.
        """
        pass

    @abstractmethod
    def get_platform_listings(self, product_id_or_name: Any) -> List[Dict[str, Any]]:
        """
        Retrieve raw platform listings for a product.
        """
        pass

    @abstractmethod
    def get_categories(self) -> List[Dict[str, Any]]:
        """
        Retrieve list of available categories and product counts.
        """
        pass

    @abstractmethod
    def get_platforms(self) -> List[str]:
        """
        Retrieve list of supported e-commerce platforms.
        """
        pass

    @abstractmethod
    def get_catalog_stats(self) -> Dict[str, Any]:
        """
        Calculate total products, total listings, genuine counts, and suspicious counts.
        """
        pass
