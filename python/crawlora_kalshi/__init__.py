"""Typed Kalshi client for the Crawlora hosted API."""

from .platform import KalshiClient, AsyncKalshiClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = KalshiClient
AsyncClient = AsyncKalshiClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Kalshi'
PLATFORM = 'kalshi'
CONTRACT_REVISION = 'sha256:691872ab4858e5b70b786e810700d5fc7087cbbfac47053c51a09e4a4e6643be'

__all__ = [
    "KalshiClient", "AsyncKalshiClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
