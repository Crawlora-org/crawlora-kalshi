<?php

declare(strict_types=1);

namespace Crawlora\Kalshi;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'kalshi';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 21;
    public const OPERATION_IDS = ["kalshi-event", "kalshi-event-history", "kalshi-event-metadata", "kalshi-events", "kalshi-exchange-schedule", "kalshi-exchange-status", "kalshi-historical-cutoff", "kalshi-historical-market", "kalshi-historical-market-history", "kalshi-historical-markets", "kalshi-historical-trades", "kalshi-market", "kalshi-market-history", "kalshi-market-orderbook", "kalshi-markets", "kalshi-markets-history", "kalshi-markets-orderbooks", "kalshi-multivariate-events", "kalshi-series", "kalshi-series-detail", "kalshi-trades"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"kalshi-event": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-event", "method": "GET", "params": [{"description": "Kalshi event ticker", "in": "path", "name": "event_ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/event/{event_ticker}", "pathParams": ["event_ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-event-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-event-history", "method": "GET", "params": [{"description": "Kalshi event ticker", "in": "path", "name": "event_ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}, {"description": "Kalshi series ticker. Defaults to the event ticker prefix before the last dash.", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}, {"description": "Include the latest candle before start_ts when supported upstream.", "in": "query", "name": "include_latest_before_start", "type": "boolean"}], "path": "/kalshi/event/{event_ticker}/history", "pathParams": ["event_ticker"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_ticker", "type": "string"}, {"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}, {"in": "query", "name": "include_latest_before_start", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "kalshi-event-metadata": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-event-metadata", "method": "GET", "params": [{"description": "Kalshi event ticker", "in": "path", "name": "event_ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/event/{event_ticker}/metadata", "pathParams": ["event_ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-events": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-events", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi series ticker filter", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Kalshi category filter", "in": "query", "name": "category", "type": "string"}, {"description": "Event status filter", "enum": ["open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"description": "Include nested market rows when supported upstream", "in": "query", "name": "with_nested_markets", "type": "boolean"}, {"description": "Include event milestones when supported upstream", "in": "query", "name": "with_milestones", "type": "boolean"}, {"description": "Minimum event close Unix timestamp in seconds", "in": "query", "name": "min_close_ts", "type": "integer"}, {"description": "Minimum event update Unix timestamp in seconds", "in": "query", "name": "min_updated_ts", "type": "integer"}], "path": "/kalshi/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "series_ticker", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "with_nested_markets", "type": "boolean"}, {"in": "query", "name": "with_milestones", "type": "boolean"}, {"in": "query", "name": "min_close_ts", "type": "integer"}, {"in": "query", "name": "min_updated_ts", "type": "integer"}], "security": ["ApiKeyAuth"]}, "kalshi-exchange-schedule": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-exchange-schedule", "method": "GET", "params": [], "path": "/kalshi/exchange/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-exchange-status": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-exchange-status", "method": "GET", "params": [], "path": "/kalshi/exchange/status", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-historical-cutoff": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-cutoff", "method": "GET", "params": [], "path": "/kalshi/historical/cutoff", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-historical-market": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-market", "method": "GET", "params": [{"description": "Kalshi historical market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXMVECROSSCATEGORY-S2026144E784A147-ED367B84557"}], "path": "/kalshi/historical/market/{ticker}", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-historical-market-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-market-history", "method": "GET", "params": [{"description": "Kalshi historical market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXMVECROSSCATEGORY-S2026144E784A147-ED367B84557"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}], "path": "/kalshi/historical/market/{ticker}/history", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}], "security": ["ApiKeyAuth"]}, "kalshi-historical-markets": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-markets", "method": "GET", "params": [{"description": "Rows to return, default 25, max 1000", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated Kalshi market tickers. Mutually exclusive with event_ticker and series_ticker.", "in": "query", "name": "tickers", "type": "string"}, {"description": "Kalshi event ticker filter. Mutually exclusive with tickers and series_ticker.", "in": "query", "name": "event_ticker", "type": "string"}, {"description": "Kalshi series ticker filter. Mutually exclusive with tickers and event_ticker.", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Multivariate event filter", "enum": ["exclude"], "in": "query", "name": "mve_filter", "type": "string"}], "path": "/kalshi/historical/markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "tickers", "type": "string"}, {"in": "query", "name": "event_ticker", "type": "string"}, {"in": "query", "name": "series_ticker", "type": "string"}, {"enum": ["exclude"], "in": "query", "name": "mve_filter", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-historical-trades": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-trades", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi market ticker filter", "in": "query", "name": "ticker", "type": "string"}, {"description": "Minimum created Unix timestamp in seconds", "in": "query", "name": "min_ts", "type": "integer"}, {"description": "Maximum created Unix timestamp in seconds", "in": "query", "name": "max_ts", "type": "integer"}], "path": "/kalshi/historical/trades", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "min_ts", "type": "integer"}, {"in": "query", "name": "max_ts", "type": "integer"}], "security": ["ApiKeyAuth"]}, "kalshi-market": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-market", "method": "GET", "params": [{"description": "Kalshi market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/market/{ticker}", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-market-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-market-history", "method": "GET", "params": [{"description": "Kalshi market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}, {"description": "Kalshi series ticker. Defaults to the market ticker prefix before the last dash.", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}, {"description": "Include the latest candle before start_ts when supported upstream.", "in": "query", "name": "include_latest_before_start", "type": "boolean"}], "path": "/kalshi/market/{ticker}/history", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_ticker", "type": "string"}, {"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}, {"in": "query", "name": "include_latest_before_start", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "kalshi-market-orderbook": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-market-orderbook", "method": "GET", "params": [{"description": "Kalshi market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/market/{ticker}/orderbook", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-markets": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-markets", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi event ticker filter", "in": "query", "name": "event_ticker", "type": "string"}, {"description": "Kalshi series ticker filter", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Market status filter", "enum": ["unopened", "open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"description": "Kalshi market ticker filter", "in": "query", "name": "ticker", "type": "string"}], "path": "/kalshi/markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "event_ticker", "type": "string"}, {"in": "query", "name": "series_ticker", "type": "string"}, {"enum": ["unopened", "open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-markets-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-markets-history", "method": "GET", "params": [{"description": "Comma-separated Kalshi market tickers. Repeated query values are also accepted.", "in": "query", "name": "market_tickers", "required": true, "type": "string", "x-example": "KXELONMARS-99,KXNEWPOPE-70"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}, {"description": "Include the latest candle before start_ts when supported upstream.", "in": "query", "name": "include_latest_before_start", "type": "boolean"}], "path": "/kalshi/markets/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "market_tickers", "required": true, "type": "string"}, {"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}, {"in": "query", "name": "include_latest_before_start", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "kalshi-markets-orderbooks": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-markets-orderbooks", "method": "GET", "params": [{"description": "Comma-separated Kalshi market tickers. Repeated query values are also accepted.", "in": "query", "name": "tickers", "required": true, "type": "string", "x-example": "KXELONMARS-99,KXNEWPOPE-70"}], "path": "/kalshi/markets/orderbooks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tickers", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-multivariate-events": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-multivariate-events", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}], "path": "/kalshi/events/multivariate", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-series": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-series", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}], "path": "/kalshi/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-series-detail": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-series-detail", "method": "GET", "params": [{"description": "Kalshi series ticker", "in": "path", "name": "series_ticker", "required": true, "type": "string", "x-example": "KXELONMARS"}], "path": "/kalshi/series/{series_ticker}", "pathParams": ["series_ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-trades": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-trades", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi market ticker filter", "in": "query", "name": "ticker", "type": "string"}, {"description": "Minimum created Unix timestamp in seconds", "in": "query", "name": "min_ts", "type": "integer"}, {"description": "Maximum created Unix timestamp in seconds", "in": "query", "name": "max_ts", "type": "integer"}], "path": "/kalshi/trades", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "min_ts", "type": "integer"}, {"in": "query", "name": "max_ts", "type": "integer"}], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-kalshi-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function event(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-event", $params, $responseType);
    }
    public function event_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-event-history", $params, $responseType);
    }
    public function event_metadata(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-event-metadata", $params, $responseType);
    }
    public function events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-events", $params, $responseType);
    }
    public function multivariate_events(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-multivariate-events", $params, $responseType);
    }
    public function exchange_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-exchange-schedule", $params, $responseType);
    }
    public function exchange_status(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-exchange-status", $params, $responseType);
    }
    public function historical_cutoff(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-historical-cutoff", $params, $responseType);
    }
    public function historical_market(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-historical-market", $params, $responseType);
    }
    public function historical_market_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-historical-market-history", $params, $responseType);
    }
    public function historical_markets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-historical-markets", $params, $responseType);
    }
    public function historical_trades(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-historical-trades", $params, $responseType);
    }
    public function market(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-market", $params, $responseType);
    }
    public function market_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-market-history", $params, $responseType);
    }
    public function market_orderbook(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-market-orderbook", $params, $responseType);
    }
    public function markets(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-markets", $params, $responseType);
    }
    public function markets_history(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-markets-history", $params, $responseType);
    }
    public function markets_orderbooks(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-markets-orderbooks", $params, $responseType);
    }
    public function series(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-series", $params, $responseType);
    }
    public function series_detail(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-series-detail", $params, $responseType);
    }
    public function trades(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("kalshi-trades", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
