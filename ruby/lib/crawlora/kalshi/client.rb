require "json"
require "net/http"
require "uri"

module Crawlora
  module Kalshi
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"kalshi-event": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-event", "method": "GET", "params": [{"description": "Kalshi event ticker", "in": "path", "name": "event_ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/event/{event_ticker}", "pathParams": ["event_ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-event-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-event-history", "method": "GET", "params": [{"description": "Kalshi event ticker", "in": "path", "name": "event_ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}, {"description": "Kalshi series ticker. Defaults to the event ticker prefix before the last dash.", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}, {"description": "Include the latest candle before start_ts when supported upstream.", "in": "query", "name": "include_latest_before_start", "type": "boolean"}], "path": "/kalshi/event/{event_ticker}/history", "pathParams": ["event_ticker"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_ticker", "type": "string"}, {"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}, {"in": "query", "name": "include_latest_before_start", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "kalshi-event-metadata": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-event-metadata", "method": "GET", "params": [{"description": "Kalshi event ticker", "in": "path", "name": "event_ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/event/{event_ticker}/metadata", "pathParams": ["event_ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-events": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-events", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi series ticker filter", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Kalshi category filter", "in": "query", "name": "category", "type": "string"}, {"description": "Event status filter", "enum": ["open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"description": "Include nested market rows when supported upstream", "in": "query", "name": "with_nested_markets", "type": "boolean"}, {"description": "Include event milestones when supported upstream", "in": "query", "name": "with_milestones", "type": "boolean"}, {"description": "Minimum event close Unix timestamp in seconds", "in": "query", "name": "min_close_ts", "type": "integer"}, {"description": "Minimum event update Unix timestamp in seconds", "in": "query", "name": "min_updated_ts", "type": "integer"}], "path": "/kalshi/events", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "series_ticker", "type": "string"}, {"in": "query", "name": "category", "type": "string"}, {"enum": ["open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "with_nested_markets", "type": "boolean"}, {"in": "query", "name": "with_milestones", "type": "boolean"}, {"in": "query", "name": "min_close_ts", "type": "integer"}, {"in": "query", "name": "min_updated_ts", "type": "integer"}], "security": ["ApiKeyAuth"]}, "kalshi-exchange-schedule": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-exchange-schedule", "method": "GET", "params": [], "path": "/kalshi/exchange/schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-exchange-status": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-exchange-status", "method": "GET", "params": [], "path": "/kalshi/exchange/status", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-historical-cutoff": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-cutoff", "method": "GET", "params": [], "path": "/kalshi/historical/cutoff", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-historical-market": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-market", "method": "GET", "params": [{"description": "Kalshi historical market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXMVECROSSCATEGORY-S2026144E784A147-ED367B84557"}], "path": "/kalshi/historical/market/{ticker}", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-historical-market-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-market-history", "method": "GET", "params": [{"description": "Kalshi historical market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXMVECROSSCATEGORY-S2026144E784A147-ED367B84557"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}], "path": "/kalshi/historical/market/{ticker}/history", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}], "security": ["ApiKeyAuth"]}, "kalshi-historical-markets": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-markets", "method": "GET", "params": [{"description": "Rows to return, default 25, max 1000", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Comma-separated Kalshi market tickers. Mutually exclusive with event_ticker and series_ticker.", "in": "query", "name": "tickers", "type": "string"}, {"description": "Kalshi event ticker filter. Mutually exclusive with tickers and series_ticker.", "in": "query", "name": "event_ticker", "type": "string"}, {"description": "Kalshi series ticker filter. Mutually exclusive with tickers and event_ticker.", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Multivariate event filter", "enum": ["exclude"], "in": "query", "name": "mve_filter", "type": "string"}], "path": "/kalshi/historical/markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "tickers", "type": "string"}, {"in": "query", "name": "event_ticker", "type": "string"}, {"in": "query", "name": "series_ticker", "type": "string"}, {"enum": ["exclude"], "in": "query", "name": "mve_filter", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-historical-trades": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-historical-trades", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi market ticker filter", "in": "query", "name": "ticker", "type": "string"}, {"description": "Minimum created Unix timestamp in seconds", "in": "query", "name": "min_ts", "type": "integer"}, {"description": "Maximum created Unix timestamp in seconds", "in": "query", "name": "max_ts", "type": "integer"}], "path": "/kalshi/historical/trades", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "min_ts", "type": "integer"}, {"in": "query", "name": "max_ts", "type": "integer"}], "security": ["ApiKeyAuth"]}, "kalshi-market": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-market", "method": "GET", "params": [{"description": "Kalshi market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/market/{ticker}", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-market-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-market-history", "method": "GET", "params": [{"description": "Kalshi market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}, {"description": "Kalshi series ticker. Defaults to the market ticker prefix before the last dash.", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}, {"description": "Include the latest candle before start_ts when supported upstream.", "in": "query", "name": "include_latest_before_start", "type": "boolean"}], "path": "/kalshi/market/{ticker}/history", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "series_ticker", "type": "string"}, {"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}, {"in": "query", "name": "include_latest_before_start", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "kalshi-market-orderbook": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-market-orderbook", "method": "GET", "params": [{"description": "Kalshi market ticker", "in": "path", "name": "ticker", "required": true, "type": "string", "x-example": "KXELONMARS-99"}], "path": "/kalshi/market/{ticker}/orderbook", "pathParams": ["ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-markets": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-markets", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi event ticker filter", "in": "query", "name": "event_ticker", "type": "string"}, {"description": "Kalshi series ticker filter", "in": "query", "name": "series_ticker", "type": "string"}, {"description": "Market status filter", "enum": ["unopened", "open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"description": "Kalshi market ticker filter", "in": "query", "name": "ticker", "type": "string"}], "path": "/kalshi/markets", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "event_ticker", "type": "string"}, {"in": "query", "name": "series_ticker", "type": "string"}, {"enum": ["unopened", "open", "closed", "settled"], "in": "query", "name": "status", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-markets-history": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-markets-history", "method": "GET", "params": [{"description": "Comma-separated Kalshi market tickers. Repeated query values are also accepted.", "in": "query", "name": "market_tickers", "required": true, "type": "string", "x-example": "KXELONMARS-99,KXNEWPOPE-70"}, {"description": "Unix start timestamp in seconds. Defaults to 7 days ago.", "in": "query", "name": "start_ts", "type": "integer"}, {"description": "Unix end timestamp in seconds. Defaults to now.", "in": "query", "name": "end_ts", "type": "integer"}, {"description": "Candlestick interval in minutes. Default: 1440.", "in": "query", "name": "period_interval", "type": "integer"}, {"description": "Include the latest candle before start_ts when supported upstream.", "in": "query", "name": "include_latest_before_start", "type": "boolean"}], "path": "/kalshi/markets/history", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "market_tickers", "required": true, "type": "string"}, {"in": "query", "name": "start_ts", "type": "integer"}, {"in": "query", "name": "end_ts", "type": "integer"}, {"in": "query", "name": "period_interval", "type": "integer"}, {"in": "query", "name": "include_latest_before_start", "type": "boolean"}], "security": ["ApiKeyAuth"]}, "kalshi-markets-orderbooks": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-markets-orderbooks", "method": "GET", "params": [{"description": "Comma-separated Kalshi market tickers. Repeated query values are also accepted.", "in": "query", "name": "tickers", "required": true, "type": "string", "x-example": "KXELONMARS-99,KXNEWPOPE-70"}], "path": "/kalshi/markets/orderbooks", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tickers", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-multivariate-events": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-multivariate-events", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}], "path": "/kalshi/events/multivariate", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-series": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-series", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}], "path": "/kalshi/series", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "kalshi-series-detail": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-series-detail", "method": "GET", "params": [{"description": "Kalshi series ticker", "in": "path", "name": "series_ticker", "required": true, "type": "string", "x-example": "KXELONMARS"}], "path": "/kalshi/series/{series_ticker}", "pathParams": ["series_ticker"], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "kalshi-trades": {"bodyParam": null, "bodyRequired": false, "id": "kalshi-trades", "method": "GET", "params": [{"description": "Rows to return, default 25, max 200", "in": "query", "name": "limit", "type": "integer"}, {"description": "Pagination cursor from a previous Kalshi response", "in": "query", "name": "cursor", "type": "string"}, {"description": "Kalshi market ticker filter", "in": "query", "name": "ticker", "type": "string"}, {"description": "Minimum created Unix timestamp in seconds", "in": "query", "name": "min_ts", "type": "integer"}, {"description": "Maximum created Unix timestamp in seconds", "in": "query", "name": "max_ts", "type": "integer"}], "path": "/kalshi/trades", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "limit", "type": "integer"}, {"in": "query", "name": "cursor", "type": "string"}, {"in": "query", "name": "ticker", "type": "string"}, {"in": "query", "name": "min_ts", "type": "integer"}, {"in": "query", "name": "max_ts", "type": "integer"}], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["kalshi-event", "kalshi-event-history", "kalshi-event-metadata", "kalshi-events", "kalshi-exchange-schedule", "kalshi-exchange-status", "kalshi-historical-cutoff", "kalshi-historical-market", "kalshi-historical-market-history", "kalshi-historical-markets", "kalshi-historical-trades", "kalshi-market", "kalshi-market-history", "kalshi-market-orderbook", "kalshi-markets", "kalshi-markets-history", "kalshi-markets-orderbooks", "kalshi-multivariate-events", "kalshi-series", "kalshi-series-detail", "kalshi-trades"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-kalshi-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('event') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-event', params, response_type: response_type)
      end
      define_method('event_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-event-history', params, response_type: response_type)
      end
      define_method('event_metadata') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-event-metadata', params, response_type: response_type)
      end
      define_method('events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-events', params, response_type: response_type)
      end
      define_method('multivariate_events') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-multivariate-events', params, response_type: response_type)
      end
      define_method('exchange_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-exchange-schedule', params, response_type: response_type)
      end
      define_method('exchange_status') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-exchange-status', params, response_type: response_type)
      end
      define_method('historical_cutoff') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-historical-cutoff', params, response_type: response_type)
      end
      define_method('historical_market') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-historical-market', params, response_type: response_type)
      end
      define_method('historical_market_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-historical-market-history', params, response_type: response_type)
      end
      define_method('historical_markets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-historical-markets', params, response_type: response_type)
      end
      define_method('historical_trades') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-historical-trades', params, response_type: response_type)
      end
      define_method('market') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-market', params, response_type: response_type)
      end
      define_method('market_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-market-history', params, response_type: response_type)
      end
      define_method('market_orderbook') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-market-orderbook', params, response_type: response_type)
      end
      define_method('markets') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-markets', params, response_type: response_type)
      end
      define_method('markets_history') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-markets-history', params, response_type: response_type)
      end
      define_method('markets_orderbooks') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-markets-orderbooks', params, response_type: response_type)
      end
      define_method('series') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-series', params, response_type: response_type)
      end
      define_method('series_detail') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-series-detail', params, response_type: response_type)
      end
      define_method('trades') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('kalshi-trades', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
