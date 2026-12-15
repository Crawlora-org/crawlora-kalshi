"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class KalshiClient(CrawloraClient):
    """Synchronous Kalshi API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-kalshi-python/0.1.0')
        super().__init__(*args, **kwargs)

    def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-event', params, response_type=response_type, timeout=timeout, headers=headers)

    def event_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-event-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def event_metadata(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-event-metadata', params, response_type=response_type, timeout=timeout, headers=headers)

    def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def multivariate_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-multivariate-events', params, response_type=response_type, timeout=timeout, headers=headers)

    def exchange_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-exchange-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def exchange_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-exchange-status', params, response_type=response_type, timeout=timeout, headers=headers)

    def historical_cutoff(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-historical-cutoff', params, response_type=response_type, timeout=timeout, headers=headers)

    def historical_market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-historical-market', params, response_type=response_type, timeout=timeout, headers=headers)

    def historical_market_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-historical-market-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def historical_markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-historical-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    def historical_trades(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-historical-trades', params, response_type=response_type, timeout=timeout, headers=headers)

    def market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-market', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-market-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def market_orderbook(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-market-orderbook', params, response_type=response_type, timeout=timeout, headers=headers)

    def markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    def markets_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-markets-history', params, response_type=response_type, timeout=timeout, headers=headers)

    def markets_orderbooks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-markets-orderbooks', params, response_type=response_type, timeout=timeout, headers=headers)

    def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-series', params, response_type=response_type, timeout=timeout, headers=headers)

    def series_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-series-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    def trades(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('kalshi-trades', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncKalshiClient(AsyncCrawloraClient):
    """Asynchronous Kalshi API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-kalshi-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def event(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-event', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-event-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def event_metadata(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-event-metadata', params, response_type=response_type, timeout=timeout, headers=headers)

    async def events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def multivariate_events(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-multivariate-events', params, response_type=response_type, timeout=timeout, headers=headers)

    async def exchange_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-exchange-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def exchange_status(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-exchange-status', params, response_type=response_type, timeout=timeout, headers=headers)

    async def historical_cutoff(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-historical-cutoff', params, response_type=response_type, timeout=timeout, headers=headers)

    async def historical_market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-historical-market', params, response_type=response_type, timeout=timeout, headers=headers)

    async def historical_market_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-historical-market-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def historical_markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-historical-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def historical_trades(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-historical-trades', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-market', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-market-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def market_orderbook(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-market-orderbook', params, response_type=response_type, timeout=timeout, headers=headers)

    async def markets(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-markets', params, response_type=response_type, timeout=timeout, headers=headers)

    async def markets_history(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-markets-history', params, response_type=response_type, timeout=timeout, headers=headers)

    async def markets_orderbooks(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-markets-orderbooks', params, response_type=response_type, timeout=timeout, headers=headers)

    async def series(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-series', params, response_type=response_type, timeout=timeout, headers=headers)

    async def series_detail(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-series-detail', params, response_type=response_type, timeout=timeout, headers=headers)

    async def trades(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('kalshi-trades', params, response_type=response_type, timeout=timeout, headers=headers)
