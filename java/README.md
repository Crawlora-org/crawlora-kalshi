# Crawlora Kalshi API client for Java

The official Java client for Crawlora's hosted Kalshi API. It exposes 21 endpoints covering public prediction markets, events, order books, and historical trades. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-kalshi</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-console) to get an API key.

```java
import net.crawlora.kalshi.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.events(Map.ofEntries(Map.entry("limit", 3)));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Kalshi API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-kalshi/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-kalshi)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=kalshi-java-api-docs)
