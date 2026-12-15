# Kalshi API endpoint reference and client usage

This reference lists all 21 public Kalshi API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/kalshi`, `crawlora-kalshi`, and `crawlora-kalshi` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Kalshi locally; Crawlora is independent from and not endorsed by Kalshi or its owners.

The package tracks the public API contract revision `sha256:691872ab4858e5b70b786e810700d5fc7087cbbfac47053c51a09e4a4e6643be` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `kalshi`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `event` | `event` | `kalshi.event` | `GET /kalshi/event/{event_ticker}` | `event_ticker` (path, required) | Kalshi event detail |
| `eventHistory` | `event_history` | `kalshi.event_history` | `GET /kalshi/event/{event_ticker}/history` | `event_ticker` (path, required), `series_ticker` (query, optional), `start_ts` (query, optional), `end_ts` (query, optional), `period_interval` (query, optional), `include_latest_before_start` (query, optional) | Kalshi event history |
| `eventMetadata` | `event_metadata` | `kalshi.event_metadata` | `GET /kalshi/event/{event_ticker}/metadata` | `event_ticker` (path, required) | Kalshi event metadata |
| `events` | `events` | `kalshi.events` | `GET /kalshi/events` | `limit` (query, optional), `cursor` (query, optional), `series_ticker` (query, optional), `category` (query, optional), `status` (query, optional; values: `open`, `closed`, `settled`), `with_nested_markets` (query, optional), `with_milestones` (query, optional), `min_close_ts` (query, optional), `min_updated_ts` (query, optional) | Kalshi events |
| `exchangeSchedule` | `exchange_schedule` | `kalshi.exchange_schedule` | `GET /kalshi/exchange/schedule` | — | Kalshi exchange schedule |
| `exchangeStatus` | `exchange_status` | `kalshi.exchange_status` | `GET /kalshi/exchange/status` | — | Kalshi exchange status |
| `historicalCutoff` | `historical_cutoff` | `kalshi.historical_cutoff` | `GET /kalshi/historical/cutoff` | — | Kalshi historical data cutoff |
| `historicalMarket` | `historical_market` | `kalshi.historical_market` | `GET /kalshi/historical/market/{ticker}` | `ticker` (path, required) | Kalshi historical market detail |
| `historicalMarketHistory` | `historical_market_history` | `kalshi.historical_market_history` | `GET /kalshi/historical/market/{ticker}/history` | `ticker` (path, required), `start_ts` (query, optional), `end_ts` (query, optional), `period_interval` (query, optional) | Kalshi historical market history |
| `historicalMarkets` | `historical_markets` | `kalshi.historical_markets` | `GET /kalshi/historical/markets` | `limit` (query, optional), `cursor` (query, optional), `tickers` (query, optional), `event_ticker` (query, optional), `series_ticker` (query, optional), `mve_filter` (query, optional; values: `exclude`) | Kalshi historical markets |
| `historicalTrades` | `historical_trades` | `kalshi.historical_trades` | `GET /kalshi/historical/trades` | `limit` (query, optional), `cursor` (query, optional), `ticker` (query, optional), `min_ts` (query, optional), `max_ts` (query, optional) | Kalshi historical trades |
| `market` | `market` | `kalshi.market` | `GET /kalshi/market/{ticker}` | `ticker` (path, required) | Kalshi market detail |
| `marketHistory` | `market_history` | `kalshi.market_history` | `GET /kalshi/market/{ticker}/history` | `ticker` (path, required), `series_ticker` (query, optional), `start_ts` (query, optional), `end_ts` (query, optional), `period_interval` (query, optional), `include_latest_before_start` (query, optional) | Kalshi market history |
| `marketOrderbook` | `market_orderbook` | `kalshi.market_orderbook` | `GET /kalshi/market/{ticker}/orderbook` | `ticker` (path, required) | Kalshi market orderbook |
| `markets` | `markets` | `kalshi.markets` | `GET /kalshi/markets` | `limit` (query, optional), `cursor` (query, optional), `event_ticker` (query, optional), `series_ticker` (query, optional), `status` (query, optional; values: `unopened`, `open`, `closed`, `settled`), `ticker` (query, optional) | Kalshi markets |
| `marketsHistory` | `markets_history` | `kalshi.markets_history` | `GET /kalshi/markets/history` | `market_tickers` (query, required), `start_ts` (query, optional), `end_ts` (query, optional), `period_interval` (query, optional), `include_latest_before_start` (query, optional) | Kalshi batch market history |
| `marketsOrderbooks` | `markets_orderbooks` | `kalshi.markets_orderbooks` | `GET /kalshi/markets/orderbooks` | `tickers` (query, required) | Kalshi batch market orderbooks |
| `multivariateEvents` | `multivariate_events` | `kalshi.multivariate_events` | `GET /kalshi/events/multivariate` | `limit` (query, optional), `cursor` (query, optional) | Kalshi multivariate events |
| `series` | `series` | `kalshi.series` | `GET /kalshi/series` | `limit` (query, optional), `cursor` (query, optional) | Kalshi series |
| `seriesDetail` | `series_detail` | `kalshi.series_detail` | `GET /kalshi/series/{series_ticker}` | `series_ticker` (path, required) | Kalshi series detail |
| `trades` | `trades` | `kalshi.trades` | `GET /kalshi/trades` | `limit` (query, optional), `cursor` (query, optional), `ticker` (query, optional), `min_ts` (query, optional), `max_ts` (query, optional) | Kalshi trades |

## Client forms

- JavaScript: import `KalshiClient` (also exported as `Client`) from `@crawlora-org/kalshi`; use `new KalshiClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `KalshiClient` (also exported as `Client`) from `crawlora_kalshi`; use `with KalshiClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncKalshiClient`, used with `async with` and `await`.
- Rust: add `crawlora-kalshi` with Cargo; import `Client` and the generated operation parameter struct, then call `client.kalshi.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
