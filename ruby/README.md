# Crawlora Kalshi API client for Ruby (`crawlora-kalshi`)

This Ruby gem calls Crawlora's hosted Kalshi API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering public prediction markets, events, order books, and historical trades; it does not call or scrape Kalshi directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-pricing)

## Install

```ruby
gem "crawlora-kalshi"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/kalshi"

client = Crawlora::Kalshi::Client.new
result = client.request("kalshi-events", JSON.parse("{\"limit\": 3}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 21 API operations.

```ruby
client = Crawlora::Kalshi::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Kalshi API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-kalshi) for account setup, the API operation reference, and release history.
