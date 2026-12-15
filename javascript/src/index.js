import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class KalshiClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-kalshi-js/0.1.0" });
    this["event"] = (...args) => this.request("kalshi-event", ...args);
    this["eventHistory"] = (...args) => this.request("kalshi-event-history", ...args);
    this["eventMetadata"] = (...args) => this.request("kalshi-event-metadata", ...args);
    this["events"] = (...args) => this.request("kalshi-events", ...args);
    this["multivariateEvents"] = (...args) => this.request("kalshi-multivariate-events", ...args);
    this["exchangeSchedule"] = (...args) => this.request("kalshi-exchange-schedule", ...args);
    this["exchangeStatus"] = (...args) => this.request("kalshi-exchange-status", ...args);
    this["historicalCutoff"] = (...args) => this.request("kalshi-historical-cutoff", ...args);
    this["historicalMarket"] = (...args) => this.request("kalshi-historical-market", ...args);
    this["historicalMarketHistory"] = (...args) => this.request("kalshi-historical-market-history", ...args);
    this["historicalMarkets"] = (...args) => this.request("kalshi-historical-markets", ...args);
    this["historicalTrades"] = (...args) => this.request("kalshi-historical-trades", ...args);
    this["market"] = (...args) => this.request("kalshi-market", ...args);
    this["marketHistory"] = (...args) => this.request("kalshi-market-history", ...args);
    this["marketOrderbook"] = (...args) => this.request("kalshi-market-orderbook", ...args);
    this["markets"] = (...args) => this.request("kalshi-markets", ...args);
    this["marketsHistory"] = (...args) => this.request("kalshi-markets-history", ...args);
    this["marketsOrderbooks"] = (...args) => this.request("kalshi-markets-orderbooks", ...args);
    this["series"] = (...args) => this.request("kalshi-series", ...args);
    this["seriesDetail"] = (...args) => this.request("kalshi-series-detail", ...args);
    this["trades"] = (...args) => this.request("kalshi-trades", ...args);
  }
}

export { KalshiClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default KalshiClient;
