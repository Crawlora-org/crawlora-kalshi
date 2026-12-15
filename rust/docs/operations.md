# Crawlora Kalshi Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `21`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| kalshi | `kalshi.event` | `kalshi-event` | `GET /kalshi/event/{event_ticker}` | `event_ticker` (path String required) | `ApiKeyAuth` | `KalshiEventResponse` |  |
| kalshi | `kalshi.event_history` | `kalshi-event-history` | `GET /kalshi/event/{event_ticker}/history` | `event_ticker` (path String required)<br>`series_ticker` (query String)<br>`start_ts` (query i64)<br>`end_ts` (query i64)<br>`period_interval` (query i64)<br>`include_latest_before_start` (query bool) | `ApiKeyAuth` | `KalshiEventHistoryResponse` |  |
| kalshi | `kalshi.event_metadata` | `kalshi-event-metadata` | `GET /kalshi/event/{event_ticker}/metadata` | `event_ticker` (path String required) | `ApiKeyAuth` | `KalshiEventMetadataResponse` |  |
| kalshi | `kalshi.events` | `kalshi-events` | `GET /kalshi/events` | `limit` (query i64)<br>`cursor` (query String)<br>`series_ticker` (query String)<br>`category` (query String)<br>`status` (query String enum{open, closed, settled})<br>`with_nested_markets` (query bool)<br>`with_milestones` (query bool)<br>`min_close_ts` (query i64)<br>`min_updated_ts` (query i64) | `ApiKeyAuth` | `KalshiEventsResponse` |  |
| kalshi | `kalshi.multivariate_events` | `kalshi-multivariate-events` | `GET /kalshi/events/multivariate` | `limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `KalshiMultivariateEventsResponse` |  |
| kalshi | `kalshi.exchange_schedule` | `kalshi-exchange-schedule` | `GET /kalshi/exchange/schedule` | none | `ApiKeyAuth` | `KalshiExchangeScheduleResponse` |  |
| kalshi | `kalshi.exchange_status` | `kalshi-exchange-status` | `GET /kalshi/exchange/status` | none | `ApiKeyAuth` | `KalshiExchangeStatusResponse` |  |
| kalshi | `kalshi.historical_cutoff` | `kalshi-historical-cutoff` | `GET /kalshi/historical/cutoff` | none | `ApiKeyAuth` | `KalshiHistoricalCutoffResponse` |  |
| kalshi | `kalshi.historical_market` | `kalshi-historical-market` | `GET /kalshi/historical/market/{ticker}` | `ticker` (path String required) | `ApiKeyAuth` | `KalshiHistoricalMarketResponse` |  |
| kalshi | `kalshi.historical_market_history` | `kalshi-historical-market-history` | `GET /kalshi/historical/market/{ticker}/history` | `ticker` (path String required)<br>`start_ts` (query i64)<br>`end_ts` (query i64)<br>`period_interval` (query i64) | `ApiKeyAuth` | `KalshiHistoricalMarketHistoryResponse` |  |
| kalshi | `kalshi.historical_markets` | `kalshi-historical-markets` | `GET /kalshi/historical/markets` | `limit` (query i64)<br>`cursor` (query String)<br>`tickers` (query String)<br>`event_ticker` (query String)<br>`series_ticker` (query String)<br>`mve_filter` (query String enum{exclude}) | `ApiKeyAuth` | `KalshiHistoricalMarketsResponse` |  |
| kalshi | `kalshi.historical_trades` | `kalshi-historical-trades` | `GET /kalshi/historical/trades` | `limit` (query i64)<br>`cursor` (query String)<br>`ticker` (query String)<br>`min_ts` (query i64)<br>`max_ts` (query i64) | `ApiKeyAuth` | `KalshiHistoricalTradesResponse` |  |
| kalshi | `kalshi.market` | `kalshi-market` | `GET /kalshi/market/{ticker}` | `ticker` (path String required) | `ApiKeyAuth` | `KalshiMarketResponse` |  |
| kalshi | `kalshi.market_history` | `kalshi-market-history` | `GET /kalshi/market/{ticker}/history` | `ticker` (path String required)<br>`series_ticker` (query String)<br>`start_ts` (query i64)<br>`end_ts` (query i64)<br>`period_interval` (query i64)<br>`include_latest_before_start` (query bool) | `ApiKeyAuth` | `KalshiMarketHistoryResponse` |  |
| kalshi | `kalshi.market_orderbook` | `kalshi-market-orderbook` | `GET /kalshi/market/{ticker}/orderbook` | `ticker` (path String required) | `ApiKeyAuth` | `KalshiMarketOrderbookResponse` |  |
| kalshi | `kalshi.markets` | `kalshi-markets` | `GET /kalshi/markets` | `limit` (query i64)<br>`cursor` (query String)<br>`event_ticker` (query String)<br>`series_ticker` (query String)<br>`status` (query String enum{unopened, open, closed, settled})<br>`ticker` (query String) | `ApiKeyAuth` | `KalshiMarketsResponse` |  |
| kalshi | `kalshi.markets_history` | `kalshi-markets-history` | `GET /kalshi/markets/history` | `market_tickers` (query String required)<br>`start_ts` (query i64)<br>`end_ts` (query i64)<br>`period_interval` (query i64)<br>`include_latest_before_start` (query bool) | `ApiKeyAuth` | `KalshiMarketsHistoryResponse` |  |
| kalshi | `kalshi.markets_orderbooks` | `kalshi-markets-orderbooks` | `GET /kalshi/markets/orderbooks` | `tickers` (query String required) | `ApiKeyAuth` | `KalshiMarketsOrderbooksResponse` |  |
| kalshi | `kalshi.series` | `kalshi-series` | `GET /kalshi/series` | `limit` (query i64)<br>`cursor` (query String) | `ApiKeyAuth` | `KalshiSeriesResponse` |  |
| kalshi | `kalshi.series_detail` | `kalshi-series-detail` | `GET /kalshi/series/{series_ticker}` | `series_ticker` (path String required) | `ApiKeyAuth` | `KalshiSeriesDetailResponse` |  |
| kalshi | `kalshi.trades` | `kalshi-trades` | `GET /kalshi/trades` | `limit` (query i64)<br>`cursor` (query String)<br>`ticker` (query String)<br>`min_ts` (query i64)<br>`max_ts` (query i64) | `ApiKeyAuth` | `KalshiTradesResponse` |  |
