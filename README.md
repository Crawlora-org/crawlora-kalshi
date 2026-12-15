# Kalshi clients for Crawlora

Official Crawlora client packages for the hosted Kalshi API. Access 21 API endpoints covering public prediction markets, events, order books, and historical trades from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Kalshi locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Kalshi or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/kalshi`](javascript/README.md)
- Python: [`crawlora-kalshi`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-kalshi`](go.mod)
- Ruby: [`crawlora-kalshi`](ruby/README.md)
- Java: [`net.crawlora:crawlora-kalshi:0.1.0`](java/README.md)
- PHP: [`crawlora/kalshi`](php/README.md)
- Rust: [`crawlora-kalshi`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 21 selected public Kalshi API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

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

## License

MIT. See [LICENSE](LICENSE).
