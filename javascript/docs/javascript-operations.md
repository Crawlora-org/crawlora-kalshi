# Crawlora Kalshi JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `21`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kalshi | `kalshi.event` | `kalshi-event` | `GET /kalshi/event/{event_ticker}` | `event_ticker` (path string required) | `ApiKeyAuth` | `KalshiEventResponse` |  |
| kalshi | `kalshi.eventHistory` | `kalshi-event-history` | `GET /kalshi/event/{event_ticker}/history` | `event_ticker` (path string required)<br>`series_ticker` (query string)<br>`start_ts` (query number)<br>`end_ts` (query number)<br>`period_interval` (query number)<br>`include_latest_before_start` (query boolean) | `ApiKeyAuth` | `KalshiEventHistoryResponse` |  |
| kalshi | `kalshi.eventMetadata` | `kalshi-event-metadata` | `GET /kalshi/event/{event_ticker}/metadata` | `event_ticker` (path string required) | `ApiKeyAuth` | `KalshiEventMetadataResponse` |  |
| kalshi | `kalshi.events` | `kalshi-events` | `GET /kalshi/events` | `limit` (query number)<br>`cursor` (query string)<br>`series_ticker` (query string)<br>`category` (query string)<br>`status` (query "open" \| "closed" \| "settled")<br>`with_nested_markets` (query boolean)<br>`with_milestones` (query boolean)<br>`min_close_ts` (query number)<br>`min_updated_ts` (query number) | `ApiKeyAuth` | `KalshiEventsResponse` |  |
| kalshi | `kalshi.multivariateEvents` | `kalshi-multivariate-events` | `GET /kalshi/events/multivariate` | `limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `KalshiMultivariateEventsResponse` |  |
| kalshi | `kalshi.exchangeSchedule` | `kalshi-exchange-schedule` | `GET /kalshi/exchange/schedule` | none | `ApiKeyAuth` | `KalshiExchangeScheduleResponse` |  |
| kalshi | `kalshi.exchangeStatus` | `kalshi-exchange-status` | `GET /kalshi/exchange/status` | none | `ApiKeyAuth` | `KalshiExchangeStatusResponse` |  |
| kalshi | `kalshi.historicalCutoff` | `kalshi-historical-cutoff` | `GET /kalshi/historical/cutoff` | none | `ApiKeyAuth` | `KalshiHistoricalCutoffResponse` |  |
| kalshi | `kalshi.historicalMarket` | `kalshi-historical-market` | `GET /kalshi/historical/market/{ticker}` | `ticker` (path string required) | `ApiKeyAuth` | `KalshiHistoricalMarketResponse` |  |
| kalshi | `kalshi.historicalMarketHistory` | `kalshi-historical-market-history` | `GET /kalshi/historical/market/{ticker}/history` | `ticker` (path string required)<br>`start_ts` (query number)<br>`end_ts` (query number)<br>`period_interval` (query number) | `ApiKeyAuth` | `KalshiHistoricalMarketHistoryResponse` |  |
| kalshi | `kalshi.historicalMarkets` | `kalshi-historical-markets` | `GET /kalshi/historical/markets` | `limit` (query number)<br>`cursor` (query string)<br>`tickers` (query string)<br>`event_ticker` (query string)<br>`series_ticker` (query string)<br>`mve_filter` (query "exclude") | `ApiKeyAuth` | `KalshiHistoricalMarketsResponse` |  |
| kalshi | `kalshi.historicalTrades` | `kalshi-historical-trades` | `GET /kalshi/historical/trades` | `limit` (query number)<br>`cursor` (query string)<br>`ticker` (query string)<br>`min_ts` (query number)<br>`max_ts` (query number) | `ApiKeyAuth` | `KalshiHistoricalTradesResponse` |  |
| kalshi | `kalshi.market` | `kalshi-market` | `GET /kalshi/market/{ticker}` | `ticker` (path string required) | `ApiKeyAuth` | `KalshiMarketResponse` |  |
| kalshi | `kalshi.marketHistory` | `kalshi-market-history` | `GET /kalshi/market/{ticker}/history` | `ticker` (path string required)<br>`series_ticker` (query string)<br>`start_ts` (query number)<br>`end_ts` (query number)<br>`period_interval` (query number)<br>`include_latest_before_start` (query boolean) | `ApiKeyAuth` | `KalshiMarketHistoryResponse` |  |
| kalshi | `kalshi.marketOrderbook` | `kalshi-market-orderbook` | `GET /kalshi/market/{ticker}/orderbook` | `ticker` (path string required) | `ApiKeyAuth` | `KalshiMarketOrderbookResponse` |  |
| kalshi | `kalshi.markets` | `kalshi-markets` | `GET /kalshi/markets` | `limit` (query number)<br>`cursor` (query string)<br>`event_ticker` (query string)<br>`series_ticker` (query string)<br>`status` (query "unopened" \| "open" \| "closed" \| "settled")<br>`ticker` (query string) | `ApiKeyAuth` | `KalshiMarketsResponse` |  |
| kalshi | `kalshi.marketsHistory` | `kalshi-markets-history` | `GET /kalshi/markets/history` | `market_tickers` (query string required)<br>`start_ts` (query number)<br>`end_ts` (query number)<br>`period_interval` (query number)<br>`include_latest_before_start` (query boolean) | `ApiKeyAuth` | `KalshiMarketsHistoryResponse` |  |
| kalshi | `kalshi.marketsOrderbooks` | `kalshi-markets-orderbooks` | `GET /kalshi/markets/orderbooks` | `tickers` (query string required) | `ApiKeyAuth` | `KalshiMarketsOrderbooksResponse` |  |
| kalshi | `kalshi.series` | `kalshi-series` | `GET /kalshi/series` | `limit` (query number)<br>`cursor` (query string) | `ApiKeyAuth` | `KalshiSeriesResponse` |  |
| kalshi | `kalshi.seriesDetail` | `kalshi-series-detail` | `GET /kalshi/series/{series_ticker}` | `series_ticker` (path string required) | `ApiKeyAuth` | `KalshiSeriesDetailResponse` |  |
| kalshi | `kalshi.trades` | `kalshi-trades` | `GET /kalshi/trades` | `limit` (query number)<br>`cursor` (query string)<br>`ticker` (query string)<br>`min_ts` (query number)<br>`max_ts` (query number) | `ApiKeyAuth` | `KalshiTradesResponse` |  |
