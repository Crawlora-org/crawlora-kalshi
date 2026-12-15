# Crawlora Kalshi API client for PHP (`crawlora/kalshi`)

This PHP package calls Crawlora's hosted Kalshi API at `https://api.crawlora.net/api/v1`. It exposes 21 endpoints covering public prediction markets, events, order books, and historical trades. It does not call or scrape Kalshi directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-pricing)

## Install

```sh
composer require crawlora/kalshi
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Kalshi\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("kalshi-events", ['limit' => 3]);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 21 API operations.

## Supported Kalshi API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-kalshi). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/docs/usage.md).
