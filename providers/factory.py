"""
Provider Factory for Fairlytics.
Instantiates DemoDataProvider or LiveDataProvider based on environment configuration.
"""

import os
from .base_provider import BaseDataProvider
from .demo_provider import DemoDataProvider
from .live_provider import LiveDataProvider

_PROVIDER_INSTANCE = None


def get_data_provider() -> BaseDataProvider:
    """
    Get the configured data provider singleton.
    Mode controlled via FAIRLYTICS_DATA_MODE env var ('demo' or 'live').
    Defaults to 'demo'.
    """
    global _PROVIDER_INSTANCE
    if _PROVIDER_INSTANCE is None:
        mode = os.getenv("FAIRLYTICS_DATA_MODE", "demo").strip().lower()
        if mode == "live":
            _PROVIDER_INSTANCE = LiveDataProvider()
        else:
            _PROVIDER_INSTANCE = DemoDataProvider()
    return _PROVIDER_INSTANCE


def reset_provider_for_testing(mode: str = "demo") -> BaseDataProvider:
    """Helper for unit tests to switch between demo and live providers dynamically."""
    global _PROVIDER_INSTANCE
    os.environ["FAIRLYTICS_DATA_MODE"] = mode
    if mode == "live":
        _PROVIDER_INSTANCE = LiveDataProvider()
    else:
        _PROVIDER_INSTANCE = DemoDataProvider()
    return _PROVIDER_INSTANCE


def get_current_source_mode() -> str:
    """Return 'demo' or 'live' representing active data source."""
    return get_data_provider().source_mode
