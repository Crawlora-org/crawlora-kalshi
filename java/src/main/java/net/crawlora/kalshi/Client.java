package net.crawlora.kalshi;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Kalshi endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 21;
    public static final List<String> OPERATION_IDS = List.of(
            "kalshi-event",
            "kalshi-event-history",
            "kalshi-event-metadata",
            "kalshi-events",
            "kalshi-exchange-schedule",
            "kalshi-exchange-status",
            "kalshi-historical-cutoff",
            "kalshi-historical-market",
            "kalshi-historical-market-history",
            "kalshi-historical-markets",
            "kalshi-historical-trades",
            "kalshi-market",
            "kalshi-market-history",
            "kalshi-market-orderbook",
            "kalshi-markets",
            "kalshi-markets-history",
            "kalshi-markets-orderbooks",
            "kalshi-multivariate-events",
            "kalshi-series",
            "kalshi-series-detail",
            "kalshi-trades"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("kalshi-event", new Operation("kalshi-event", "GET", "/kalshi/event/{event_ticker}", Map.ofEntries(Map.entry("event_ticker", new Param("event_ticker", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-event-history", new Operation("kalshi-event-history", "GET", "/kalshi/event/{event_ticker}/history", Map.ofEntries(Map.entry("event_ticker", new Param("event_ticker", "path", true, "string", List.of(), "csv")), Map.entry("series_ticker", new Param("series_ticker", "query", false, "string", List.of(), "csv")), Map.entry("start_ts", new Param("start_ts", "query", false, "integer", List.of(), "csv")), Map.entry("end_ts", new Param("end_ts", "query", false, "integer", List.of(), "csv")), Map.entry("period_interval", new Param("period_interval", "query", false, "integer", List.of(), "csv")), Map.entry("include_latest_before_start", new Param("include_latest_before_start", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-event-metadata", new Operation("kalshi-event-metadata", "GET", "/kalshi/event/{event_ticker}/metadata", Map.ofEntries(Map.entry("event_ticker", new Param("event_ticker", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-events", new Operation("kalshi-events", "GET", "/kalshi/events", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("series_ticker", new Param("series_ticker", "query", false, "string", List.of(), "csv")), Map.entry("category", new Param("category", "query", false, "string", List.of(), "csv")), Map.entry("status", new Param("status", "query", false, "string", List.of("open", "closed", "settled"), "csv")), Map.entry("with_nested_markets", new Param("with_nested_markets", "query", false, "boolean", List.of(), "csv")), Map.entry("with_milestones", new Param("with_milestones", "query", false, "boolean", List.of(), "csv")), Map.entry("min_close_ts", new Param("min_close_ts", "query", false, "integer", List.of(), "csv")), Map.entry("min_updated_ts", new Param("min_updated_ts", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-multivariate-events", new Operation("kalshi-multivariate-events", "GET", "/kalshi/events/multivariate", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-exchange-schedule", new Operation("kalshi-exchange-schedule", "GET", "/kalshi/exchange/schedule", Map.of(), List.of("application/json")));
        operations.put("kalshi-exchange-status", new Operation("kalshi-exchange-status", "GET", "/kalshi/exchange/status", Map.of(), List.of("application/json")));
        operations.put("kalshi-historical-cutoff", new Operation("kalshi-historical-cutoff", "GET", "/kalshi/historical/cutoff", Map.of(), List.of("application/json")));
        operations.put("kalshi-historical-market", new Operation("kalshi-historical-market", "GET", "/kalshi/historical/market/{ticker}", Map.ofEntries(Map.entry("ticker", new Param("ticker", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-historical-market-history", new Operation("kalshi-historical-market-history", "GET", "/kalshi/historical/market/{ticker}/history", Map.ofEntries(Map.entry("ticker", new Param("ticker", "path", true, "string", List.of(), "csv")), Map.entry("start_ts", new Param("start_ts", "query", false, "integer", List.of(), "csv")), Map.entry("end_ts", new Param("end_ts", "query", false, "integer", List.of(), "csv")), Map.entry("period_interval", new Param("period_interval", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-historical-markets", new Operation("kalshi-historical-markets", "GET", "/kalshi/historical/markets", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("tickers", new Param("tickers", "query", false, "string", List.of(), "csv")), Map.entry("event_ticker", new Param("event_ticker", "query", false, "string", List.of(), "csv")), Map.entry("series_ticker", new Param("series_ticker", "query", false, "string", List.of(), "csv")), Map.entry("mve_filter", new Param("mve_filter", "query", false, "string", List.of("exclude"), "csv"))), List.of("application/json")));
        operations.put("kalshi-historical-trades", new Operation("kalshi-historical-trades", "GET", "/kalshi/historical/trades", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("min_ts", new Param("min_ts", "query", false, "integer", List.of(), "csv")), Map.entry("max_ts", new Param("max_ts", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-market", new Operation("kalshi-market", "GET", "/kalshi/market/{ticker}", Map.ofEntries(Map.entry("ticker", new Param("ticker", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-market-history", new Operation("kalshi-market-history", "GET", "/kalshi/market/{ticker}/history", Map.ofEntries(Map.entry("ticker", new Param("ticker", "path", true, "string", List.of(), "csv")), Map.entry("series_ticker", new Param("series_ticker", "query", false, "string", List.of(), "csv")), Map.entry("start_ts", new Param("start_ts", "query", false, "integer", List.of(), "csv")), Map.entry("end_ts", new Param("end_ts", "query", false, "integer", List.of(), "csv")), Map.entry("period_interval", new Param("period_interval", "query", false, "integer", List.of(), "csv")), Map.entry("include_latest_before_start", new Param("include_latest_before_start", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-market-orderbook", new Operation("kalshi-market-orderbook", "GET", "/kalshi/market/{ticker}/orderbook", Map.ofEntries(Map.entry("ticker", new Param("ticker", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-markets", new Operation("kalshi-markets", "GET", "/kalshi/markets", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("event_ticker", new Param("event_ticker", "query", false, "string", List.of(), "csv")), Map.entry("series_ticker", new Param("series_ticker", "query", false, "string", List.of(), "csv")), Map.entry("status", new Param("status", "query", false, "string", List.of("unopened", "open", "closed", "settled"), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-markets-history", new Operation("kalshi-markets-history", "GET", "/kalshi/markets/history", Map.ofEntries(Map.entry("market_tickers", new Param("market_tickers", "query", true, "string", List.of(), "csv")), Map.entry("start_ts", new Param("start_ts", "query", false, "integer", List.of(), "csv")), Map.entry("end_ts", new Param("end_ts", "query", false, "integer", List.of(), "csv")), Map.entry("period_interval", new Param("period_interval", "query", false, "integer", List.of(), "csv")), Map.entry("include_latest_before_start", new Param("include_latest_before_start", "query", false, "boolean", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-markets-orderbooks", new Operation("kalshi-markets-orderbooks", "GET", "/kalshi/markets/orderbooks", Map.ofEntries(Map.entry("tickers", new Param("tickers", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-series", new Operation("kalshi-series", "GET", "/kalshi/series", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-series-detail", new Operation("kalshi-series-detail", "GET", "/kalshi/series/{series_ticker}", Map.ofEntries(Map.entry("series_ticker", new Param("series_ticker", "path", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("kalshi-trades", new Operation("kalshi-trades", "GET", "/kalshi/trades", Map.ofEntries(Map.entry("limit", new Param("limit", "query", false, "integer", List.of(), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv")), Map.entry("ticker", new Param("ticker", "query", false, "string", List.of(), "csv")), Map.entry("min_ts", new Param("min_ts", "query", false, "integer", List.of(), "csv")), Map.entry("max_ts", new Param("max_ts", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Kalshi operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        boolean hasBodyParam = !operation.bodyParam().isEmpty();
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (hasBodyParam) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (hasBodyParam) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else if (post) {
            builder.POST(HttpRequest.BodyPublishers.noBody());
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object event(Map<String, ?> params) { return request("kalshi-event", params); }
    public Object eventHistory(Map<String, ?> params) { return request("kalshi-event-history", params); }
    public Object eventMetadata(Map<String, ?> params) { return request("kalshi-event-metadata", params); }
    public Object events(Map<String, ?> params) { return request("kalshi-events", params); }
    public Object multivariateEvents(Map<String, ?> params) { return request("kalshi-multivariate-events", params); }
    public Object exchangeSchedule(Map<String, ?> params) { return request("kalshi-exchange-schedule", params); }
    public Object exchangeStatus(Map<String, ?> params) { return request("kalshi-exchange-status", params); }
    public Object historicalCutoff(Map<String, ?> params) { return request("kalshi-historical-cutoff", params); }
    public Object historicalMarket(Map<String, ?> params) { return request("kalshi-historical-market", params); }
    public Object historicalMarketHistory(Map<String, ?> params) { return request("kalshi-historical-market-history", params); }
    public Object historicalMarkets(Map<String, ?> params) { return request("kalshi-historical-markets", params); }
    public Object historicalTrades(Map<String, ?> params) { return request("kalshi-historical-trades", params); }
    public Object market(Map<String, ?> params) { return request("kalshi-market", params); }
    public Object marketHistory(Map<String, ?> params) { return request("kalshi-market-history", params); }
    public Object marketOrderbook(Map<String, ?> params) { return request("kalshi-market-orderbook", params); }
    public Object markets(Map<String, ?> params) { return request("kalshi-markets", params); }
    public Object marketsHistory(Map<String, ?> params) { return request("kalshi-markets-history", params); }
    public Object marketsOrderbooks(Map<String, ?> params) { return request("kalshi-markets-orderbooks", params); }
    public Object series(Map<String, ?> params) { return request("kalshi-series", params); }
    public Object seriesDetail(Map<String, ?> params) { return request("kalshi-series-detail", params); }
    public Object trades(Map<String, ?> params) { return request("kalshi-trades", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
