# crawlora-kalshi — Kalshi API client for Python

Python client for Crawlora's hosted Kalshi API. It exposes 21 API endpoints covering public prediction markets, events, order books, and historical trades. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-python-homepage); the package does not run a browser or scrape
Kalshi locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Kalshi or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-python-pricing)

## Install

```sh
python -m pip install crawlora-kalshi
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_kalshi import KalshiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with KalshiClient(api_key=api_key) as client:
    result_1 = client.events(limit=3)
    print(result_1)
    result_2 = client.exchange_status()
    print(result_2)
```

The package also exports `Client` as an alias for `KalshiClient`. Operation
methods are available directly in snake_case and through the `kalshi`
group. The async package client is `AsyncKalshiClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_kalshi import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.events(limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/examples/python.py) for a complete usage example.

## Supported Kalshi API endpoints

This package exposes every route below through direct snake_case methods and the `kalshi` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/kalshi/event/{event_ticker}` | `kalshi-event` | Kalshi event detail |
| `GET` | `/kalshi/event/{event_ticker}/history` | `kalshi-event-history` | Kalshi event history |
| `GET` | `/kalshi/event/{event_ticker}/metadata` | `kalshi-event-metadata` | Kalshi event metadata |
| `GET` | `/kalshi/events` | `kalshi-events` | Kalshi events |
| `GET` | `/kalshi/events/multivariate` | `kalshi-multivariate-events` | Kalshi multivariate events |
| `GET` | `/kalshi/exchange/schedule` | `kalshi-exchange-schedule` | Kalshi exchange schedule |
| `GET` | `/kalshi/exchange/status` | `kalshi-exchange-status` | Kalshi exchange status |
| `GET` | `/kalshi/historical/cutoff` | `kalshi-historical-cutoff` | Kalshi historical data cutoff |
| `GET` | `/kalshi/historical/market/{ticker}` | `kalshi-historical-market` | Kalshi historical market detail |
| `GET` | `/kalshi/historical/market/{ticker}/history` | `kalshi-historical-market-history` | Kalshi historical market history |
| `GET` | `/kalshi/historical/markets` | `kalshi-historical-markets` | Kalshi historical markets |
| `GET` | `/kalshi/historical/trades` | `kalshi-historical-trades` | Kalshi historical trades |
| `GET` | `/kalshi/market/{ticker}` | `kalshi-market` | Kalshi market detail |
| `GET` | `/kalshi/market/{ticker}/history` | `kalshi-market-history` | Kalshi market history |
| `GET` | `/kalshi/market/{ticker}/orderbook` | `kalshi-market-orderbook` | Kalshi market orderbook |
| `GET` | `/kalshi/markets` | `kalshi-markets` | Kalshi markets |
| `GET` | `/kalshi/markets/history` | `kalshi-markets-history` | Kalshi batch market history |
| `GET` | `/kalshi/markets/orderbooks` | `kalshi-markets-orderbooks` | Kalshi batch market orderbooks |
| `GET` | `/kalshi/series` | `kalshi-series` | Kalshi series |
| `GET` | `/kalshi/series/{series_ticker}` | `kalshi-series-detail` | Kalshi series detail |
| `GET` | `/kalshi/trades` | `kalshi-trades` | Kalshi trades |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
