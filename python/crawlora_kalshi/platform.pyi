from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelKalshiTradesResponseDoc = TypedDict('ModelKalshiTradesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiTradesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiTradesResponse = TypedDict('ModelKalshiTradesResponse', {
    'cursor': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'max_ts': NotRequired[int],
    'min_ts': NotRequired[int],
    'source_url': NotRequired[str],
    'ticker': NotRequired[str],
    'trades': NotRequired[list[ModelKalshiTradeRow]],
}, total=False)

ModelKalshiTradeRow = TypedDict('ModelKalshiTradeRow', {
    'count': NotRequired[float],
    'created_time': NotRequired[str],
    'created_ts': NotRequired[int],
    'is_block_trade': NotRequired[bool],
    'no_price': NotRequired[float],
    'taker_book_side': NotRequired[str],
    'taker_outcome_side': NotRequired[str],
    'taker_side': NotRequired[str],
    'ticker': NotRequired[str],
    'trade_id': NotRequired[str],
    'yes_price': NotRequired[float],
}, total=False)

ModelKalshiSeriesDetailResponseDoc = TypedDict('ModelKalshiSeriesDetailResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiSeriesDetailResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiSeriesDetailResponse = TypedDict('ModelKalshiSeriesDetailResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'series': NotRequired[ModelKalshiSeriesRow],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiSeriesRow = TypedDict('ModelKalshiSeriesRow', {
    'category': NotRequired[str],
    'contract_terms_url': NotRequired[str],
    'contract_url': NotRequired[str],
    'fee_multiplier': NotRequired[float],
    'fee_type': NotRequired[str],
    'frequency': NotRequired[str],
    'last_updated': NotRequired[str],
    'series_ticker': NotRequired[str],
    'settlement_sources': NotRequired[list[ModelKalshiSettlementSource]],
    'title': NotRequired[str],
}, total=False)

ModelKalshiSettlementSource = TypedDict('ModelKalshiSettlementSource', {
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelKalshiSeriesResponseDoc = TypedDict('ModelKalshiSeriesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiSeriesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiSeriesResponse = TypedDict('ModelKalshiSeriesResponse', {
    'cursor': NotRequired[str],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'series': NotRequired[list[ModelKalshiSeriesRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiBatchOrderBookResponseDoc = TypedDict('ModelKalshiBatchOrderBookResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiBatchOrderBookResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiBatchOrderBookResponse = TypedDict('ModelKalshiBatchOrderBookResponse', {
    'books': NotRequired[list[ModelKalshiOrderBookResponse]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'tickers': NotRequired[list[str]],
}, total=False)

ModelKalshiOrderBookResponse = TypedDict('ModelKalshiOrderBookResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'no': NotRequired[list[ModelKalshiOrderBookLevel]],
    'raw_unit_hint': NotRequired[str],
    'source_url': NotRequired[str],
    'ticker': NotRequired[str],
    'yes': NotRequired[list[ModelKalshiOrderBookLevel]],
}, total=False)

ModelKalshiOrderBookLevel = TypedDict('ModelKalshiOrderBookLevel', {
    'price': NotRequired[float],
    'size': NotRequired[float],
}, total=False)

ModelKalshiBatchMarketHistoryResponseDoc = TypedDict('ModelKalshiBatchMarketHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiBatchMarketHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiBatchMarketHistoryResponse = TypedDict('ModelKalshiBatchMarketHistoryResponse', {
    'end_ts': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'include_latest_before_start': NotRequired[bool],
    'markets': NotRequired[list[ModelKalshiMarketHistoryResponse]],
    'period_interval': NotRequired[int],
    'source_url': NotRequired[str],
    'start_ts': NotRequired[int],
    'tickers': NotRequired[list[str]],
}, total=False)

ModelKalshiMarketHistoryResponse = TypedDict('ModelKalshiMarketHistoryResponse', {
    'candlesticks': NotRequired[list[ModelKalshiMarketCandlestick]],
    'end_ts': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'include_latest_before_start': NotRequired[bool],
    'period_interval': NotRequired[int],
    'series_ticker': NotRequired[str],
    'source_url': NotRequired[str],
    'start_ts': NotRequired[int],
    'ticker': NotRequired[str],
}, total=False)

ModelKalshiMarketCandlestick = TypedDict('ModelKalshiMarketCandlestick', {
    'end_period_at': NotRequired[str],
    'end_period_ts': NotRequired[int],
    'open_interest': NotRequired[float],
    'price': NotRequired[ModelKalshiCandleOhlc],
    'volume': NotRequired[float],
    'yes_ask': NotRequired[ModelKalshiCandleOhlc],
    'yes_bid': NotRequired[ModelKalshiCandleOhlc],
}, total=False)

ModelKalshiCandleOhlc = TypedDict('ModelKalshiCandleOhlc', {
    'close': NotRequired[float],
    'high': NotRequired[float],
    'low': NotRequired[float],
    'mean': NotRequired[float],
    'open': NotRequired[float],
    'previous': NotRequired[float],
}, total=False)

ModelKalshiMarketsResponseDoc = TypedDict('ModelKalshiMarketsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiMarketsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiMarketsResponse = TypedDict('ModelKalshiMarketsResponse', {
    'cursor': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'markets': NotRequired[list[ModelKalshiMarketRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiMarketRow = TypedDict('ModelKalshiMarketRow', {
    'close_time': NotRequired[str],
    'event_ticker': NotRequired[str],
    'expiration_time': NotRequired[str],
    'last_price': NotRequired[float],
    'liquidity': NotRequired[float],
    'market_type': NotRequired[str],
    'no_ask': NotRequired[float],
    'no_bid': NotRequired[float],
    'open_interest': NotRequired[float],
    'open_time': NotRequired[str],
    'previous_price': NotRequired[float],
    'response_price_unit': NotRequired[str],
    'result': NotRequired[str],
    'rules_primary': NotRequired[str],
    'status': NotRequired[str],
    'sub_title': NotRequired[str],
    'ticker': NotRequired[str],
    'title': NotRequired[str],
    'volume': NotRequired[float],
    'volume_24h': NotRequired[float],
    'yes_ask': NotRequired[float],
    'yes_bid': NotRequired[float],
}, total=False)

ModelKalshiOrderBookResponseDoc = TypedDict('ModelKalshiOrderBookResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiOrderBookResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiMarketHistoryResponseDoc = TypedDict('ModelKalshiMarketHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiMarketHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiMarketResponseDoc = TypedDict('ModelKalshiMarketResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiMarketResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiMarketResponse = TypedDict('ModelKalshiMarketResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'market': NotRequired[ModelKalshiMarketRow],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiHistoricalTradesResponseDoc = TypedDict('ModelKalshiHistoricalTradesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiHistoricalTradesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiHistoricalTradesResponse = TypedDict('ModelKalshiHistoricalTradesResponse', {
    'cursor': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'max_ts': NotRequired[int],
    'min_ts': NotRequired[int],
    'source_url': NotRequired[str],
    'ticker': NotRequired[str],
    'trades': NotRequired[list[ModelKalshiTradeRow]],
}, total=False)

ModelKalshiHistoricalMarketsResponseDoc = TypedDict('ModelKalshiHistoricalMarketsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiHistoricalMarketsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiHistoricalMarketsResponse = TypedDict('ModelKalshiHistoricalMarketsResponse', {
    'cursor': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'markets': NotRequired[list[ModelKalshiMarketRow]],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiHistoricalMarketResponseDoc = TypedDict('ModelKalshiHistoricalMarketResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiHistoricalMarketResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiHistoricalMarketResponse = TypedDict('ModelKalshiHistoricalMarketResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'market': NotRequired[ModelKalshiMarketRow],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiHistoricalCutoffResponseDoc = TypedDict('ModelKalshiHistoricalCutoffResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiHistoricalCutoffResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiHistoricalCutoffResponse = TypedDict('ModelKalshiHistoricalCutoffResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'market_settled_at': NotRequired[str],
    'orders_updated_at': NotRequired[str],
    'source_url': NotRequired[str],
    'trades_created_at': NotRequired[str],
}, total=False)

ModelKalshiExchangeStatusResponseDoc = TypedDict('ModelKalshiExchangeStatusResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiExchangeStatusResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiExchangeStatusResponse = TypedDict('ModelKalshiExchangeStatusResponse', {
    'exchange_active': NotRequired[bool],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'trading_active': NotRequired[bool],
}, total=False)

ModelKalshiExchangeScheduleResponseDoc = TypedDict('ModelKalshiExchangeScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiExchangeScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiExchangeScheduleResponse = TypedDict('ModelKalshiExchangeScheduleResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'maintenance_windows': NotRequired[list[ModelKalshiExchangeMaintenanceWindow]],
    'source_url': NotRequired[str],
    'standard_hours': NotRequired[list[ModelKalshiExchangeStandardHours]],
}, total=False)

ModelKalshiExchangeStandardHours = TypedDict('ModelKalshiExchangeStandardHours', {
    'end_time': NotRequired[str],
    'friday': NotRequired[list[ModelKalshiExchangeHoursBlock]],
    'monday': NotRequired[list[ModelKalshiExchangeHoursBlock]],
    'saturday': NotRequired[list[ModelKalshiExchangeHoursBlock]],
    'start_time': NotRequired[str],
    'sunday': NotRequired[list[ModelKalshiExchangeHoursBlock]],
    'thursday': NotRequired[list[ModelKalshiExchangeHoursBlock]],
    'tuesday': NotRequired[list[ModelKalshiExchangeHoursBlock]],
    'wednesday': NotRequired[list[ModelKalshiExchangeHoursBlock]],
}, total=False)

ModelKalshiExchangeHoursBlock = TypedDict('ModelKalshiExchangeHoursBlock', {
    'close_time': NotRequired[str],
    'open_time': NotRequired[str],
}, total=False)

ModelKalshiExchangeMaintenanceWindow = TypedDict('ModelKalshiExchangeMaintenanceWindow', {
    'end_time': NotRequired[str],
    'reason': NotRequired[str],
    'start_time': NotRequired[str],
}, total=False)

ModelKalshiMultivariateEventsResponseDoc = TypedDict('ModelKalshiMultivariateEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiMultivariateEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiMultivariateEventsResponse = TypedDict('ModelKalshiMultivariateEventsResponse', {
    'cursor': NotRequired[str],
    'events': NotRequired[list[ModelKalshiEventRow]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiEventRow = TypedDict('ModelKalshiEventRow', {
    'available_on_brokers': NotRequired[bool],
    'category': NotRequired[str],
    'collateral_return_type': NotRequired[str],
    'event_ticker': NotRequired[str],
    'last_updated': NotRequired[str],
    'markets': NotRequired[list[ModelKalshiMarketRow]],
    'mutually_exclusive': NotRequired[bool],
    'series_ticker': NotRequired[str],
    'strike_period': NotRequired[str],
    'sub_title': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelKalshiEventsResponseDoc = TypedDict('ModelKalshiEventsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiEventsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiEventsResponse = TypedDict('ModelKalshiEventsResponse', {
    'cursor': NotRequired[str],
    'events': NotRequired[list[ModelKalshiEventRow]],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'limit': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiEventMetadataResponseDoc = TypedDict('ModelKalshiEventMetadataResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiEventMetadataResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiEventMetadataResponse = TypedDict('ModelKalshiEventMetadataResponse', {
    'competition': NotRequired[ModelKalshiCompetition],
    'competition_scope': NotRequired[str],
    'event_ticker': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'featured_image_url': NotRequired[str],
    'fetched_at': NotRequired[str],
    'image_url': NotRequired[str],
    'market_details': NotRequired[list[ModelKalshiMarketDetail]],
    'settlement_sources': NotRequired[list[ModelKalshiSettlementSource]],
    'source_url': NotRequired[str],
}, total=False)

ModelKalshiMarketDetail = TypedDict('ModelKalshiMarketDetail', {
    'color_code': NotRequired[str],
    'image_url': NotRequired[str],
    'market_ticker': NotRequired[str],
}, total=False)

ModelKalshiCompetition = TypedDict('ModelKalshiCompetition', {
    'id': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelKalshiEventHistoryResponseDoc = TypedDict('ModelKalshiEventHistoryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiEventHistoryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiEventHistoryResponse = TypedDict('ModelKalshiEventHistoryResponse', {
    'adjusted_end_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'event_ticker': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'include_latest_before_start': NotRequired[bool],
    'market_tickers': NotRequired[list[str]],
    'markets': NotRequired[list[ModelKalshiMarketHistoryResponse]],
    'period_interval': NotRequired[int],
    'series_ticker': NotRequired[str],
    'source_url': NotRequired[str],
    'start_ts': NotRequired[int],
}, total=False)

ModelKalshiEventResponseDoc = TypedDict('ModelKalshiEventResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelKalshiEventResponse],
    'msg': NotRequired[str],
}, total=False)

ModelKalshiEventResponse = TypedDict('ModelKalshiEventResponse', {
    'event': NotRequired[ModelKalshiEventRow],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'markets': NotRequired[list[ModelKalshiMarketRow]],
    'source_url': NotRequired[str],
}, total=False)

KalshiEventResponse = ModelKalshiEventResponseDoc
KalshiEventParams = TypedDict('KalshiEventParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventHistoryResponse = ModelKalshiEventHistoryResponseDoc
KalshiEventHistoryParams = TypedDict('KalshiEventHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiEventMetadataResponse = ModelKalshiEventMetadataResponseDoc
KalshiEventMetadataParams = TypedDict('KalshiEventMetadataParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventsResponse = ModelKalshiEventsResponseDoc
KalshiEventsParams = TypedDict('KalshiEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'series_ticker': NotRequired[str],
    'category': NotRequired[str],
    'status': NotRequired[Literal['open', 'closed', 'settled']],
    'with_nested_markets': NotRequired[bool],
    'with_milestones': NotRequired[bool],
    'min_close_ts': NotRequired[int],
    'min_updated_ts': NotRequired[int],
}, total=False)

KalshiMultivariateEventsResponse = ModelKalshiMultivariateEventsResponseDoc
KalshiMultivariateEventsParams = TypedDict('KalshiMultivariateEventsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiExchangeScheduleResponse = ModelKalshiExchangeScheduleResponseDoc
KalshiExchangeScheduleParams = TypedDict('KalshiExchangeScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KalshiExchangeStatusResponse = ModelKalshiExchangeStatusResponseDoc
KalshiExchangeStatusParams = TypedDict('KalshiExchangeStatusParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KalshiHistoricalCutoffResponse = ModelKalshiHistoricalCutoffResponseDoc
KalshiHistoricalCutoffParams = TypedDict('KalshiHistoricalCutoffParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

KalshiHistoricalMarketResponse = ModelKalshiHistoricalMarketResponseDoc
KalshiHistoricalMarketParams = TypedDict('KalshiHistoricalMarketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ticker': Required[str],
}, total=False)

KalshiHistoricalMarketHistoryResponse = ModelKalshiMarketHistoryResponseDoc
KalshiHistoricalMarketHistoryParams = TypedDict('KalshiHistoricalMarketHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ticker': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
}, total=False)

KalshiHistoricalMarketsResponse = ModelKalshiHistoricalMarketsResponseDoc
KalshiHistoricalMarketsParams = TypedDict('KalshiHistoricalMarketsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'tickers': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'mve_filter': NotRequired[Literal['exclude']],
}, total=False)

KalshiHistoricalTradesResponse = ModelKalshiHistoricalTradesResponseDoc
KalshiHistoricalTradesParams = TypedDict('KalshiHistoricalTradesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)

KalshiMarketResponse = ModelKalshiMarketResponseDoc
KalshiMarketParams = TypedDict('KalshiMarketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ticker': Required[str],
}, total=False)

KalshiMarketHistoryResponse = ModelKalshiMarketHistoryResponseDoc
KalshiMarketHistoryParams = TypedDict('KalshiMarketHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketOrderbookResponse = ModelKalshiOrderBookResponseDoc
KalshiMarketOrderbookParams = TypedDict('KalshiMarketOrderbookParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'ticker': Required[str],
}, total=False)

KalshiMarketsResponse = ModelKalshiMarketsResponseDoc
KalshiMarketsParams = TypedDict('KalshiMarketsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'status': NotRequired[Literal['unopened', 'open', 'closed', 'settled']],
    'ticker': NotRequired[str],
}, total=False)

KalshiMarketsHistoryResponse = ModelKalshiBatchMarketHistoryResponseDoc
KalshiMarketsHistoryParams = TypedDict('KalshiMarketsHistoryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'market_tickers': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketsOrderbooksResponse = ModelKalshiBatchOrderBookResponseDoc
KalshiMarketsOrderbooksParams = TypedDict('KalshiMarketsOrderbooksParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tickers': Required[str],
}, total=False)

KalshiSeriesResponse = ModelKalshiSeriesResponseDoc
KalshiSeriesParams = TypedDict('KalshiSeriesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiSeriesDetailResponse = ModelKalshiSeriesDetailResponseDoc
KalshiSeriesDetailParams = TypedDict('KalshiSeriesDetailParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series_ticker': Required[str],
}, total=False)

KalshiTradesResponse = ModelKalshiTradesResponseDoc
KalshiTradesParams = TypedDict('KalshiTradesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)

class KalshiGroup:
    @overload
    def event(self, **params: Unpack[KalshiEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[KalshiEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[KalshiEventDefaultParams]) -> KalshiEventResponse: ...
    @overload
    def event_history(self, **params: Unpack[KalshiEventHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def event_history(self, **params: Unpack[KalshiEventHistoryTextResponseParams]) -> str: ...
    @overload
    def event_history(self, **params: Unpack[KalshiEventHistoryDefaultParams]) -> KalshiEventHistoryResponse: ...
    @overload
    def event_metadata(self, **params: Unpack[KalshiEventMetadataStreamParams]) -> BinaryIO: ...
    @overload
    def event_metadata(self, **params: Unpack[KalshiEventMetadataTextResponseParams]) -> str: ...
    @overload
    def event_metadata(self, **params: Unpack[KalshiEventMetadataDefaultParams]) -> KalshiEventMetadataResponse: ...
    @overload
    def events(self, **params: Unpack[KalshiEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[KalshiEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[KalshiEventsDefaultParams]) -> KalshiEventsResponse: ...
    @overload
    def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsStreamParams]) -> BinaryIO: ...
    @overload
    def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsTextResponseParams]) -> str: ...
    @overload
    def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsDefaultParams]) -> KalshiMultivariateEventsResponse: ...
    @overload
    def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleTextResponseParams]) -> str: ...
    @overload
    def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleDefaultParams]) -> KalshiExchangeScheduleResponse: ...
    @overload
    def exchange_status(self, **params: Unpack[KalshiExchangeStatusStreamParams]) -> BinaryIO: ...
    @overload
    def exchange_status(self, **params: Unpack[KalshiExchangeStatusTextResponseParams]) -> str: ...
    @overload
    def exchange_status(self, **params: Unpack[KalshiExchangeStatusDefaultParams]) -> KalshiExchangeStatusResponse: ...
    @overload
    def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffStreamParams]) -> BinaryIO: ...
    @overload
    def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffTextResponseParams]) -> str: ...
    @overload
    def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffDefaultParams]) -> KalshiHistoricalCutoffResponse: ...
    @overload
    def historical_market(self, **params: Unpack[KalshiHistoricalMarketStreamParams]) -> BinaryIO: ...
    @overload
    def historical_market(self, **params: Unpack[KalshiHistoricalMarketTextResponseParams]) -> str: ...
    @overload
    def historical_market(self, **params: Unpack[KalshiHistoricalMarketDefaultParams]) -> KalshiHistoricalMarketResponse: ...
    @overload
    def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryTextResponseParams]) -> str: ...
    @overload
    def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryDefaultParams]) -> KalshiHistoricalMarketHistoryResponse: ...
    @overload
    def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsTextResponseParams]) -> str: ...
    @overload
    def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsDefaultParams]) -> KalshiHistoricalMarketsResponse: ...
    @overload
    def historical_trades(self, **params: Unpack[KalshiHistoricalTradesStreamParams]) -> BinaryIO: ...
    @overload
    def historical_trades(self, **params: Unpack[KalshiHistoricalTradesTextResponseParams]) -> str: ...
    @overload
    def historical_trades(self, **params: Unpack[KalshiHistoricalTradesDefaultParams]) -> KalshiHistoricalTradesResponse: ...
    @overload
    def market(self, **params: Unpack[KalshiMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[KalshiMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[KalshiMarketDefaultParams]) -> KalshiMarketResponse: ...
    @overload
    def market_history(self, **params: Unpack[KalshiMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def market_history(self, **params: Unpack[KalshiMarketHistoryTextResponseParams]) -> str: ...
    @overload
    def market_history(self, **params: Unpack[KalshiMarketHistoryDefaultParams]) -> KalshiMarketHistoryResponse: ...
    @overload
    def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookStreamParams]) -> BinaryIO: ...
    @overload
    def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookTextResponseParams]) -> str: ...
    @overload
    def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookDefaultParams]) -> KalshiMarketOrderbookResponse: ...
    @overload
    def markets(self, **params: Unpack[KalshiMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def markets(self, **params: Unpack[KalshiMarketsTextResponseParams]) -> str: ...
    @overload
    def markets(self, **params: Unpack[KalshiMarketsDefaultParams]) -> KalshiMarketsResponse: ...
    @overload
    def markets_history(self, **params: Unpack[KalshiMarketsHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def markets_history(self, **params: Unpack[KalshiMarketsHistoryTextResponseParams]) -> str: ...
    @overload
    def markets_history(self, **params: Unpack[KalshiMarketsHistoryDefaultParams]) -> KalshiMarketsHistoryResponse: ...
    @overload
    def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksStreamParams]) -> BinaryIO: ...
    @overload
    def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksTextResponseParams]) -> str: ...
    @overload
    def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksDefaultParams]) -> KalshiMarketsOrderbooksResponse: ...
    @overload
    def series(self, **params: Unpack[KalshiSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[KalshiSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[KalshiSeriesDefaultParams]) -> KalshiSeriesResponse: ...
    @overload
    def series_detail(self, **params: Unpack[KalshiSeriesDetailStreamParams]) -> BinaryIO: ...
    @overload
    def series_detail(self, **params: Unpack[KalshiSeriesDetailTextResponseParams]) -> str: ...
    @overload
    def series_detail(self, **params: Unpack[KalshiSeriesDetailDefaultParams]) -> KalshiSeriesDetailResponse: ...
    @overload
    def trades(self, **params: Unpack[KalshiTradesStreamParams]) -> BinaryIO: ...
    @overload
    def trades(self, **params: Unpack[KalshiTradesTextResponseParams]) -> str: ...
    @overload
    def trades(self, **params: Unpack[KalshiTradesDefaultParams]) -> KalshiTradesResponse: ...

OperationId = Literal[
    'kalshi-event',
    'kalshi-event-history',
    'kalshi-event-metadata',
    'kalshi-events',
    'kalshi-multivariate-events',
    'kalshi-exchange-schedule',
    'kalshi-exchange-status',
    'kalshi-historical-cutoff',
    'kalshi-historical-market',
    'kalshi-historical-market-history',
    'kalshi-historical-markets',
    'kalshi-historical-trades',
    'kalshi-market',
    'kalshi-market-history',
    'kalshi-market-orderbook',
    'kalshi-markets',
    'kalshi-markets-history',
    'kalshi-markets-orderbooks',
    'kalshi-series',
    'kalshi-series-detail',
    'kalshi-trades',
]

class CrawloraClient:
    kalshi: KalshiGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-event'],
        params: KalshiEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-event-history'],
        params: KalshiEventHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-event-metadata'],
        params: KalshiEventMetadataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventMetadataResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-events'],
        params: KalshiEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-multivariate-events'],
        params: KalshiMultivariateEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMultivariateEventsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-exchange-schedule'],
        params: KalshiExchangeScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiExchangeScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-exchange-status'],
        params: KalshiExchangeStatusParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiExchangeStatusResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-historical-cutoff'],
        params: KalshiHistoricalCutoffParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalCutoffResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-historical-market'],
        params: KalshiHistoricalMarketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalMarketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-historical-market-history'],
        params: KalshiHistoricalMarketHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalMarketHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-historical-markets'],
        params: KalshiHistoricalMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalMarketsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-historical-trades'],
        params: KalshiHistoricalTradesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalTradesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-market'],
        params: KalshiMarketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-market-history'],
        params: KalshiMarketHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-market-orderbook'],
        params: KalshiMarketOrderbookParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketOrderbookResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-markets'],
        params: KalshiMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-markets-history'],
        params: KalshiMarketsHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketsHistoryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-markets-orderbooks'],
        params: KalshiMarketsOrderbooksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketsOrderbooksResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-series'],
        params: KalshiSeriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiSeriesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-series-detail'],
        params: KalshiSeriesDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiSeriesDetailResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['kalshi-trades'],
        params: KalshiTradesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiTradesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-event'],
        params: KalshiEventParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-event-history'],
        params: KalshiEventHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-event-metadata'],
        params: KalshiEventMetadataParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventMetadataResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-events'],
        params: KalshiEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-multivariate-events'],
        params: KalshiMultivariateEventsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMultivariateEventsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-exchange-schedule'],
        params: KalshiExchangeScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiExchangeScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-exchange-status'],
        params: KalshiExchangeStatusParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiExchangeStatusResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-historical-cutoff'],
        params: KalshiHistoricalCutoffParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalCutoffResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-historical-market'],
        params: KalshiHistoricalMarketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalMarketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-historical-market-history'],
        params: KalshiHistoricalMarketHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalMarketHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-historical-markets'],
        params: KalshiHistoricalMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalMarketsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-historical-trades'],
        params: KalshiHistoricalTradesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiHistoricalTradesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-market'],
        params: KalshiMarketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-market-history'],
        params: KalshiMarketHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-market-orderbook'],
        params: KalshiMarketOrderbookParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketOrderbookResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-markets'],
        params: KalshiMarketsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-markets-history'],
        params: KalshiMarketsHistoryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketsHistoryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-markets-orderbooks'],
        params: KalshiMarketsOrderbooksParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiMarketsOrderbooksResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-series'],
        params: KalshiSeriesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiSeriesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-series-detail'],
        params: KalshiSeriesDetailParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiSeriesDetailResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['kalshi-trades'],
        params: KalshiTradesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> KalshiTradesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class KalshiClient(CrawloraClient):
    def __enter__(self) -> KalshiClient: ...
    @overload
    def event(self, **params: Unpack[KalshiEventStreamParams]) -> BinaryIO: ...
    @overload
    def event(self, **params: Unpack[KalshiEventTextResponseParams]) -> str: ...
    @overload
    def event(self, **params: Unpack[KalshiEventDefaultParams]) -> KalshiEventResponse: ...
    @overload
    def event_history(self, **params: Unpack[KalshiEventHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def event_history(self, **params: Unpack[KalshiEventHistoryTextResponseParams]) -> str: ...
    @overload
    def event_history(self, **params: Unpack[KalshiEventHistoryDefaultParams]) -> KalshiEventHistoryResponse: ...
    @overload
    def event_metadata(self, **params: Unpack[KalshiEventMetadataStreamParams]) -> BinaryIO: ...
    @overload
    def event_metadata(self, **params: Unpack[KalshiEventMetadataTextResponseParams]) -> str: ...
    @overload
    def event_metadata(self, **params: Unpack[KalshiEventMetadataDefaultParams]) -> KalshiEventMetadataResponse: ...
    @overload
    def events(self, **params: Unpack[KalshiEventsStreamParams]) -> BinaryIO: ...
    @overload
    def events(self, **params: Unpack[KalshiEventsTextResponseParams]) -> str: ...
    @overload
    def events(self, **params: Unpack[KalshiEventsDefaultParams]) -> KalshiEventsResponse: ...
    @overload
    def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsStreamParams]) -> BinaryIO: ...
    @overload
    def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsTextResponseParams]) -> str: ...
    @overload
    def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsDefaultParams]) -> KalshiMultivariateEventsResponse: ...
    @overload
    def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleTextResponseParams]) -> str: ...
    @overload
    def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleDefaultParams]) -> KalshiExchangeScheduleResponse: ...
    @overload
    def exchange_status(self, **params: Unpack[KalshiExchangeStatusStreamParams]) -> BinaryIO: ...
    @overload
    def exchange_status(self, **params: Unpack[KalshiExchangeStatusTextResponseParams]) -> str: ...
    @overload
    def exchange_status(self, **params: Unpack[KalshiExchangeStatusDefaultParams]) -> KalshiExchangeStatusResponse: ...
    @overload
    def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffStreamParams]) -> BinaryIO: ...
    @overload
    def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffTextResponseParams]) -> str: ...
    @overload
    def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffDefaultParams]) -> KalshiHistoricalCutoffResponse: ...
    @overload
    def historical_market(self, **params: Unpack[KalshiHistoricalMarketStreamParams]) -> BinaryIO: ...
    @overload
    def historical_market(self, **params: Unpack[KalshiHistoricalMarketTextResponseParams]) -> str: ...
    @overload
    def historical_market(self, **params: Unpack[KalshiHistoricalMarketDefaultParams]) -> KalshiHistoricalMarketResponse: ...
    @overload
    def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryTextResponseParams]) -> str: ...
    @overload
    def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryDefaultParams]) -> KalshiHistoricalMarketHistoryResponse: ...
    @overload
    def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsTextResponseParams]) -> str: ...
    @overload
    def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsDefaultParams]) -> KalshiHistoricalMarketsResponse: ...
    @overload
    def historical_trades(self, **params: Unpack[KalshiHistoricalTradesStreamParams]) -> BinaryIO: ...
    @overload
    def historical_trades(self, **params: Unpack[KalshiHistoricalTradesTextResponseParams]) -> str: ...
    @overload
    def historical_trades(self, **params: Unpack[KalshiHistoricalTradesDefaultParams]) -> KalshiHistoricalTradesResponse: ...
    @overload
    def market(self, **params: Unpack[KalshiMarketStreamParams]) -> BinaryIO: ...
    @overload
    def market(self, **params: Unpack[KalshiMarketTextResponseParams]) -> str: ...
    @overload
    def market(self, **params: Unpack[KalshiMarketDefaultParams]) -> KalshiMarketResponse: ...
    @overload
    def market_history(self, **params: Unpack[KalshiMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def market_history(self, **params: Unpack[KalshiMarketHistoryTextResponseParams]) -> str: ...
    @overload
    def market_history(self, **params: Unpack[KalshiMarketHistoryDefaultParams]) -> KalshiMarketHistoryResponse: ...
    @overload
    def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookStreamParams]) -> BinaryIO: ...
    @overload
    def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookTextResponseParams]) -> str: ...
    @overload
    def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookDefaultParams]) -> KalshiMarketOrderbookResponse: ...
    @overload
    def markets(self, **params: Unpack[KalshiMarketsStreamParams]) -> BinaryIO: ...
    @overload
    def markets(self, **params: Unpack[KalshiMarketsTextResponseParams]) -> str: ...
    @overload
    def markets(self, **params: Unpack[KalshiMarketsDefaultParams]) -> KalshiMarketsResponse: ...
    @overload
    def markets_history(self, **params: Unpack[KalshiMarketsHistoryStreamParams]) -> BinaryIO: ...
    @overload
    def markets_history(self, **params: Unpack[KalshiMarketsHistoryTextResponseParams]) -> str: ...
    @overload
    def markets_history(self, **params: Unpack[KalshiMarketsHistoryDefaultParams]) -> KalshiMarketsHistoryResponse: ...
    @overload
    def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksStreamParams]) -> BinaryIO: ...
    @overload
    def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksTextResponseParams]) -> str: ...
    @overload
    def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksDefaultParams]) -> KalshiMarketsOrderbooksResponse: ...
    @overload
    def series(self, **params: Unpack[KalshiSeriesStreamParams]) -> BinaryIO: ...
    @overload
    def series(self, **params: Unpack[KalshiSeriesTextResponseParams]) -> str: ...
    @overload
    def series(self, **params: Unpack[KalshiSeriesDefaultParams]) -> KalshiSeriesResponse: ...
    @overload
    def series_detail(self, **params: Unpack[KalshiSeriesDetailStreamParams]) -> BinaryIO: ...
    @overload
    def series_detail(self, **params: Unpack[KalshiSeriesDetailTextResponseParams]) -> str: ...
    @overload
    def series_detail(self, **params: Unpack[KalshiSeriesDetailDefaultParams]) -> KalshiSeriesDetailResponse: ...
    @overload
    def trades(self, **params: Unpack[KalshiTradesStreamParams]) -> BinaryIO: ...
    @overload
    def trades(self, **params: Unpack[KalshiTradesTextResponseParams]) -> str: ...
    @overload
    def trades(self, **params: Unpack[KalshiTradesDefaultParams]) -> KalshiTradesResponse: ...

class AsyncKalshiClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncKalshiClient: ...
    kalshi: _AsyncKalshiGroup
    @overload
    async def event(self, **params: Unpack[KalshiEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[KalshiEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[KalshiEventDefaultParams]) -> KalshiEventResponse: ...
    @overload
    async def event_history(self, **params: Unpack[KalshiEventHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def event_history(self, **params: Unpack[KalshiEventHistoryTextResponseParams]) -> str: ...
    @overload
    async def event_history(self, **params: Unpack[KalshiEventHistoryDefaultParams]) -> KalshiEventHistoryResponse: ...
    @overload
    async def event_metadata(self, **params: Unpack[KalshiEventMetadataStreamParams]) -> BinaryIO: ...
    @overload
    async def event_metadata(self, **params: Unpack[KalshiEventMetadataTextResponseParams]) -> str: ...
    @overload
    async def event_metadata(self, **params: Unpack[KalshiEventMetadataDefaultParams]) -> KalshiEventMetadataResponse: ...
    @overload
    async def events(self, **params: Unpack[KalshiEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[KalshiEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[KalshiEventsDefaultParams]) -> KalshiEventsResponse: ...
    @overload
    async def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsTextResponseParams]) -> str: ...
    @overload
    async def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsDefaultParams]) -> KalshiMultivariateEventsResponse: ...
    @overload
    async def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleTextResponseParams]) -> str: ...
    @overload
    async def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleDefaultParams]) -> KalshiExchangeScheduleResponse: ...
    @overload
    async def exchange_status(self, **params: Unpack[KalshiExchangeStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange_status(self, **params: Unpack[KalshiExchangeStatusTextResponseParams]) -> str: ...
    @overload
    async def exchange_status(self, **params: Unpack[KalshiExchangeStatusDefaultParams]) -> KalshiExchangeStatusResponse: ...
    @overload
    async def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffTextResponseParams]) -> str: ...
    @overload
    async def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffDefaultParams]) -> KalshiHistoricalCutoffResponse: ...
    @overload
    async def historical_market(self, **params: Unpack[KalshiHistoricalMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_market(self, **params: Unpack[KalshiHistoricalMarketTextResponseParams]) -> str: ...
    @overload
    async def historical_market(self, **params: Unpack[KalshiHistoricalMarketDefaultParams]) -> KalshiHistoricalMarketResponse: ...
    @overload
    async def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryTextResponseParams]) -> str: ...
    @overload
    async def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryDefaultParams]) -> KalshiHistoricalMarketHistoryResponse: ...
    @overload
    async def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsTextResponseParams]) -> str: ...
    @overload
    async def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsDefaultParams]) -> KalshiHistoricalMarketsResponse: ...
    @overload
    async def historical_trades(self, **params: Unpack[KalshiHistoricalTradesStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_trades(self, **params: Unpack[KalshiHistoricalTradesTextResponseParams]) -> str: ...
    @overload
    async def historical_trades(self, **params: Unpack[KalshiHistoricalTradesDefaultParams]) -> KalshiHistoricalTradesResponse: ...
    @overload
    async def market(self, **params: Unpack[KalshiMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[KalshiMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[KalshiMarketDefaultParams]) -> KalshiMarketResponse: ...
    @overload
    async def market_history(self, **params: Unpack[KalshiMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def market_history(self, **params: Unpack[KalshiMarketHistoryTextResponseParams]) -> str: ...
    @overload
    async def market_history(self, **params: Unpack[KalshiMarketHistoryDefaultParams]) -> KalshiMarketHistoryResponse: ...
    @overload
    async def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookStreamParams]) -> BinaryIO: ...
    @overload
    async def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookTextResponseParams]) -> str: ...
    @overload
    async def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookDefaultParams]) -> KalshiMarketOrderbookResponse: ...
    @overload
    async def markets(self, **params: Unpack[KalshiMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def markets(self, **params: Unpack[KalshiMarketsTextResponseParams]) -> str: ...
    @overload
    async def markets(self, **params: Unpack[KalshiMarketsDefaultParams]) -> KalshiMarketsResponse: ...
    @overload
    async def markets_history(self, **params: Unpack[KalshiMarketsHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def markets_history(self, **params: Unpack[KalshiMarketsHistoryTextResponseParams]) -> str: ...
    @overload
    async def markets_history(self, **params: Unpack[KalshiMarketsHistoryDefaultParams]) -> KalshiMarketsHistoryResponse: ...
    @overload
    async def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksStreamParams]) -> BinaryIO: ...
    @overload
    async def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksTextResponseParams]) -> str: ...
    @overload
    async def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksDefaultParams]) -> KalshiMarketsOrderbooksResponse: ...
    @overload
    async def series(self, **params: Unpack[KalshiSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[KalshiSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[KalshiSeriesDefaultParams]) -> KalshiSeriesResponse: ...
    @overload
    async def series_detail(self, **params: Unpack[KalshiSeriesDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def series_detail(self, **params: Unpack[KalshiSeriesDetailTextResponseParams]) -> str: ...
    @overload
    async def series_detail(self, **params: Unpack[KalshiSeriesDetailDefaultParams]) -> KalshiSeriesDetailResponse: ...
    @overload
    async def trades(self, **params: Unpack[KalshiTradesStreamParams]) -> BinaryIO: ...
    @overload
    async def trades(self, **params: Unpack[KalshiTradesTextResponseParams]) -> str: ...
    @overload
    async def trades(self, **params: Unpack[KalshiTradesDefaultParams]) -> KalshiTradesResponse: ...

class _AsyncKalshiGroup:
    @overload
    async def event(self, **params: Unpack[KalshiEventStreamParams]) -> BinaryIO: ...
    @overload
    async def event(self, **params: Unpack[KalshiEventTextResponseParams]) -> str: ...
    @overload
    async def event(self, **params: Unpack[KalshiEventDefaultParams]) -> KalshiEventResponse: ...
    @overload
    async def event_history(self, **params: Unpack[KalshiEventHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def event_history(self, **params: Unpack[KalshiEventHistoryTextResponseParams]) -> str: ...
    @overload
    async def event_history(self, **params: Unpack[KalshiEventHistoryDefaultParams]) -> KalshiEventHistoryResponse: ...
    @overload
    async def event_metadata(self, **params: Unpack[KalshiEventMetadataStreamParams]) -> BinaryIO: ...
    @overload
    async def event_metadata(self, **params: Unpack[KalshiEventMetadataTextResponseParams]) -> str: ...
    @overload
    async def event_metadata(self, **params: Unpack[KalshiEventMetadataDefaultParams]) -> KalshiEventMetadataResponse: ...
    @overload
    async def events(self, **params: Unpack[KalshiEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def events(self, **params: Unpack[KalshiEventsTextResponseParams]) -> str: ...
    @overload
    async def events(self, **params: Unpack[KalshiEventsDefaultParams]) -> KalshiEventsResponse: ...
    @overload
    async def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsStreamParams]) -> BinaryIO: ...
    @overload
    async def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsTextResponseParams]) -> str: ...
    @overload
    async def multivariate_events(self, **params: Unpack[KalshiMultivariateEventsDefaultParams]) -> KalshiMultivariateEventsResponse: ...
    @overload
    async def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleTextResponseParams]) -> str: ...
    @overload
    async def exchange_schedule(self, **params: Unpack[KalshiExchangeScheduleDefaultParams]) -> KalshiExchangeScheduleResponse: ...
    @overload
    async def exchange_status(self, **params: Unpack[KalshiExchangeStatusStreamParams]) -> BinaryIO: ...
    @overload
    async def exchange_status(self, **params: Unpack[KalshiExchangeStatusTextResponseParams]) -> str: ...
    @overload
    async def exchange_status(self, **params: Unpack[KalshiExchangeStatusDefaultParams]) -> KalshiExchangeStatusResponse: ...
    @overload
    async def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffTextResponseParams]) -> str: ...
    @overload
    async def historical_cutoff(self, **params: Unpack[KalshiHistoricalCutoffDefaultParams]) -> KalshiHistoricalCutoffResponse: ...
    @overload
    async def historical_market(self, **params: Unpack[KalshiHistoricalMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_market(self, **params: Unpack[KalshiHistoricalMarketTextResponseParams]) -> str: ...
    @overload
    async def historical_market(self, **params: Unpack[KalshiHistoricalMarketDefaultParams]) -> KalshiHistoricalMarketResponse: ...
    @overload
    async def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryTextResponseParams]) -> str: ...
    @overload
    async def historical_market_history(self, **params: Unpack[KalshiHistoricalMarketHistoryDefaultParams]) -> KalshiHistoricalMarketHistoryResponse: ...
    @overload
    async def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsTextResponseParams]) -> str: ...
    @overload
    async def historical_markets(self, **params: Unpack[KalshiHistoricalMarketsDefaultParams]) -> KalshiHistoricalMarketsResponse: ...
    @overload
    async def historical_trades(self, **params: Unpack[KalshiHistoricalTradesStreamParams]) -> BinaryIO: ...
    @overload
    async def historical_trades(self, **params: Unpack[KalshiHistoricalTradesTextResponseParams]) -> str: ...
    @overload
    async def historical_trades(self, **params: Unpack[KalshiHistoricalTradesDefaultParams]) -> KalshiHistoricalTradesResponse: ...
    @overload
    async def market(self, **params: Unpack[KalshiMarketStreamParams]) -> BinaryIO: ...
    @overload
    async def market(self, **params: Unpack[KalshiMarketTextResponseParams]) -> str: ...
    @overload
    async def market(self, **params: Unpack[KalshiMarketDefaultParams]) -> KalshiMarketResponse: ...
    @overload
    async def market_history(self, **params: Unpack[KalshiMarketHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def market_history(self, **params: Unpack[KalshiMarketHistoryTextResponseParams]) -> str: ...
    @overload
    async def market_history(self, **params: Unpack[KalshiMarketHistoryDefaultParams]) -> KalshiMarketHistoryResponse: ...
    @overload
    async def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookStreamParams]) -> BinaryIO: ...
    @overload
    async def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookTextResponseParams]) -> str: ...
    @overload
    async def market_orderbook(self, **params: Unpack[KalshiMarketOrderbookDefaultParams]) -> KalshiMarketOrderbookResponse: ...
    @overload
    async def markets(self, **params: Unpack[KalshiMarketsStreamParams]) -> BinaryIO: ...
    @overload
    async def markets(self, **params: Unpack[KalshiMarketsTextResponseParams]) -> str: ...
    @overload
    async def markets(self, **params: Unpack[KalshiMarketsDefaultParams]) -> KalshiMarketsResponse: ...
    @overload
    async def markets_history(self, **params: Unpack[KalshiMarketsHistoryStreamParams]) -> BinaryIO: ...
    @overload
    async def markets_history(self, **params: Unpack[KalshiMarketsHistoryTextResponseParams]) -> str: ...
    @overload
    async def markets_history(self, **params: Unpack[KalshiMarketsHistoryDefaultParams]) -> KalshiMarketsHistoryResponse: ...
    @overload
    async def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksStreamParams]) -> BinaryIO: ...
    @overload
    async def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksTextResponseParams]) -> str: ...
    @overload
    async def markets_orderbooks(self, **params: Unpack[KalshiMarketsOrderbooksDefaultParams]) -> KalshiMarketsOrderbooksResponse: ...
    @overload
    async def series(self, **params: Unpack[KalshiSeriesStreamParams]) -> BinaryIO: ...
    @overload
    async def series(self, **params: Unpack[KalshiSeriesTextResponseParams]) -> str: ...
    @overload
    async def series(self, **params: Unpack[KalshiSeriesDefaultParams]) -> KalshiSeriesResponse: ...
    @overload
    async def series_detail(self, **params: Unpack[KalshiSeriesDetailStreamParams]) -> BinaryIO: ...
    @overload
    async def series_detail(self, **params: Unpack[KalshiSeriesDetailTextResponseParams]) -> str: ...
    @overload
    async def series_detail(self, **params: Unpack[KalshiSeriesDetailDefaultParams]) -> KalshiSeriesDetailResponse: ...
    @overload
    async def trades(self, **params: Unpack[KalshiTradesStreamParams]) -> BinaryIO: ...
    @overload
    async def trades(self, **params: Unpack[KalshiTradesTextResponseParams]) -> str: ...
    @overload
    async def trades(self, **params: Unpack[KalshiTradesDefaultParams]) -> KalshiTradesResponse: ...

KalshiEventDefaultParams = TypedDict('KalshiEventDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventTextResponseParams = TypedDict('KalshiEventTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventStreamParams = TypedDict('KalshiEventStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventHistoryDefaultParams = TypedDict('KalshiEventHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiEventHistoryTextResponseParams = TypedDict('KalshiEventHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiEventHistoryStreamParams = TypedDict('KalshiEventHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiEventMetadataDefaultParams = TypedDict('KalshiEventMetadataDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventMetadataTextResponseParams = TypedDict('KalshiEventMetadataTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventMetadataStreamParams = TypedDict('KalshiEventMetadataStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'event_ticker': Required[str],
}, total=False)

KalshiEventsDefaultParams = TypedDict('KalshiEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'series_ticker': NotRequired[str],
    'category': NotRequired[str],
    'status': NotRequired[Literal['open', 'closed', 'settled']],
    'with_nested_markets': NotRequired[bool],
    'with_milestones': NotRequired[bool],
    'min_close_ts': NotRequired[int],
    'min_updated_ts': NotRequired[int],
}, total=False)

KalshiEventsTextResponseParams = TypedDict('KalshiEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'series_ticker': NotRequired[str],
    'category': NotRequired[str],
    'status': NotRequired[Literal['open', 'closed', 'settled']],
    'with_nested_markets': NotRequired[bool],
    'with_milestones': NotRequired[bool],
    'min_close_ts': NotRequired[int],
    'min_updated_ts': NotRequired[int],
}, total=False)

KalshiEventsStreamParams = TypedDict('KalshiEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'series_ticker': NotRequired[str],
    'category': NotRequired[str],
    'status': NotRequired[Literal['open', 'closed', 'settled']],
    'with_nested_markets': NotRequired[bool],
    'with_milestones': NotRequired[bool],
    'min_close_ts': NotRequired[int],
    'min_updated_ts': NotRequired[int],
}, total=False)

KalshiMultivariateEventsDefaultParams = TypedDict('KalshiMultivariateEventsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiMultivariateEventsTextResponseParams = TypedDict('KalshiMultivariateEventsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiMultivariateEventsStreamParams = TypedDict('KalshiMultivariateEventsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiExchangeScheduleDefaultParams = TypedDict('KalshiExchangeScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KalshiExchangeScheduleTextResponseParams = TypedDict('KalshiExchangeScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KalshiExchangeScheduleStreamParams = TypedDict('KalshiExchangeScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KalshiExchangeStatusDefaultParams = TypedDict('KalshiExchangeStatusDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KalshiExchangeStatusTextResponseParams = TypedDict('KalshiExchangeStatusTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KalshiExchangeStatusStreamParams = TypedDict('KalshiExchangeStatusStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KalshiHistoricalCutoffDefaultParams = TypedDict('KalshiHistoricalCutoffDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

KalshiHistoricalCutoffTextResponseParams = TypedDict('KalshiHistoricalCutoffTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

KalshiHistoricalCutoffStreamParams = TypedDict('KalshiHistoricalCutoffStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

KalshiHistoricalMarketDefaultParams = TypedDict('KalshiHistoricalMarketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ticker': Required[str],
}, total=False)

KalshiHistoricalMarketTextResponseParams = TypedDict('KalshiHistoricalMarketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ticker': Required[str],
}, total=False)

KalshiHistoricalMarketStreamParams = TypedDict('KalshiHistoricalMarketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ticker': Required[str],
}, total=False)

KalshiHistoricalMarketHistoryDefaultParams = TypedDict('KalshiHistoricalMarketHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ticker': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
}, total=False)

KalshiHistoricalMarketHistoryTextResponseParams = TypedDict('KalshiHistoricalMarketHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ticker': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
}, total=False)

KalshiHistoricalMarketHistoryStreamParams = TypedDict('KalshiHistoricalMarketHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ticker': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
}, total=False)

KalshiHistoricalMarketsDefaultParams = TypedDict('KalshiHistoricalMarketsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'tickers': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'mve_filter': NotRequired[Literal['exclude']],
}, total=False)

KalshiHistoricalMarketsTextResponseParams = TypedDict('KalshiHistoricalMarketsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'tickers': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'mve_filter': NotRequired[Literal['exclude']],
}, total=False)

KalshiHistoricalMarketsStreamParams = TypedDict('KalshiHistoricalMarketsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'tickers': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'mve_filter': NotRequired[Literal['exclude']],
}, total=False)

KalshiHistoricalTradesDefaultParams = TypedDict('KalshiHistoricalTradesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)

KalshiHistoricalTradesTextResponseParams = TypedDict('KalshiHistoricalTradesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)

KalshiHistoricalTradesStreamParams = TypedDict('KalshiHistoricalTradesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)

KalshiMarketDefaultParams = TypedDict('KalshiMarketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ticker': Required[str],
}, total=False)

KalshiMarketTextResponseParams = TypedDict('KalshiMarketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ticker': Required[str],
}, total=False)

KalshiMarketStreamParams = TypedDict('KalshiMarketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ticker': Required[str],
}, total=False)

KalshiMarketHistoryDefaultParams = TypedDict('KalshiMarketHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketHistoryTextResponseParams = TypedDict('KalshiMarketHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketHistoryStreamParams = TypedDict('KalshiMarketHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ticker': Required[str],
    'series_ticker': NotRequired[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketOrderbookDefaultParams = TypedDict('KalshiMarketOrderbookDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'ticker': Required[str],
}, total=False)

KalshiMarketOrderbookTextResponseParams = TypedDict('KalshiMarketOrderbookTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'ticker': Required[str],
}, total=False)

KalshiMarketOrderbookStreamParams = TypedDict('KalshiMarketOrderbookStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'ticker': Required[str],
}, total=False)

KalshiMarketsDefaultParams = TypedDict('KalshiMarketsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'status': NotRequired[Literal['unopened', 'open', 'closed', 'settled']],
    'ticker': NotRequired[str],
}, total=False)

KalshiMarketsTextResponseParams = TypedDict('KalshiMarketsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'status': NotRequired[Literal['unopened', 'open', 'closed', 'settled']],
    'ticker': NotRequired[str],
}, total=False)

KalshiMarketsStreamParams = TypedDict('KalshiMarketsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'event_ticker': NotRequired[str],
    'series_ticker': NotRequired[str],
    'status': NotRequired[Literal['unopened', 'open', 'closed', 'settled']],
    'ticker': NotRequired[str],
}, total=False)

KalshiMarketsHistoryDefaultParams = TypedDict('KalshiMarketsHistoryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'market_tickers': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketsHistoryTextResponseParams = TypedDict('KalshiMarketsHistoryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'market_tickers': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketsHistoryStreamParams = TypedDict('KalshiMarketsHistoryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'market_tickers': Required[str],
    'start_ts': NotRequired[int],
    'end_ts': NotRequired[int],
    'period_interval': NotRequired[int],
    'include_latest_before_start': NotRequired[bool],
}, total=False)

KalshiMarketsOrderbooksDefaultParams = TypedDict('KalshiMarketsOrderbooksDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tickers': Required[str],
}, total=False)

KalshiMarketsOrderbooksTextResponseParams = TypedDict('KalshiMarketsOrderbooksTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tickers': Required[str],
}, total=False)

KalshiMarketsOrderbooksStreamParams = TypedDict('KalshiMarketsOrderbooksStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tickers': Required[str],
}, total=False)

KalshiSeriesDefaultParams = TypedDict('KalshiSeriesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiSeriesTextResponseParams = TypedDict('KalshiSeriesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiSeriesStreamParams = TypedDict('KalshiSeriesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
}, total=False)

KalshiSeriesDetailDefaultParams = TypedDict('KalshiSeriesDetailDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series_ticker': Required[str],
}, total=False)

KalshiSeriesDetailTextResponseParams = TypedDict('KalshiSeriesDetailTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series_ticker': Required[str],
}, total=False)

KalshiSeriesDetailStreamParams = TypedDict('KalshiSeriesDetailStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series_ticker': Required[str],
}, total=False)

KalshiTradesDefaultParams = TypedDict('KalshiTradesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)

KalshiTradesTextResponseParams = TypedDict('KalshiTradesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)

KalshiTradesStreamParams = TypedDict('KalshiTradesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'limit': NotRequired[int],
    'cursor': NotRequired[str],
    'ticker': NotRequired[str],
    'min_ts': NotRequired[int],
    'max_ts': NotRequired[int],
}, total=False)
