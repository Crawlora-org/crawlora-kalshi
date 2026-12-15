import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class KalshiClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  event(params: OperationParamsMap["kalshi-event"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventHistory(params: OperationParamsMap["kalshi-event-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  eventMetadata(params: OperationParamsMap["kalshi-event-metadata"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  events(params?: OperationParamsMap["kalshi-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  multivariateEvents(params?: OperationParamsMap["kalshi-multivariate-events"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  exchangeSchedule(params?: OperationParamsMap["kalshi-exchange-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  exchangeStatus(params?: OperationParamsMap["kalshi-exchange-status"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  historicalCutoff(params?: OperationParamsMap["kalshi-historical-cutoff"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  historicalMarket(params: OperationParamsMap["kalshi-historical-market"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  historicalMarketHistory(params: OperationParamsMap["kalshi-historical-market-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  historicalMarkets(params?: OperationParamsMap["kalshi-historical-markets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  historicalTrades(params?: OperationParamsMap["kalshi-historical-trades"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  market(params: OperationParamsMap["kalshi-market"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketHistory(params: OperationParamsMap["kalshi-market-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketOrderbook(params: OperationParamsMap["kalshi-market-orderbook"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  markets(params?: OperationParamsMap["kalshi-markets"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketsHistory(params: OperationParamsMap["kalshi-markets-history"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  marketsOrderbooks(params: OperationParamsMap["kalshi-markets-orderbooks"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  series(params?: OperationParamsMap["kalshi-series"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seriesDetail(params: OperationParamsMap["kalshi-series-detail"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  trades(params?: OperationParamsMap["kalshi-trades"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  event(params: OperationParamsMap["kalshi-event"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventHistory(params: OperationParamsMap["kalshi-event-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  eventMetadata(params: OperationParamsMap["kalshi-event-metadata"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  events(params?: OperationParamsMap["kalshi-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  multivariateEvents(params?: OperationParamsMap["kalshi-multivariate-events"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  exchangeSchedule(params?: OperationParamsMap["kalshi-exchange-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  exchangeStatus(params?: OperationParamsMap["kalshi-exchange-status"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  historicalCutoff(params?: OperationParamsMap["kalshi-historical-cutoff"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  historicalMarket(params: OperationParamsMap["kalshi-historical-market"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  historicalMarketHistory(params: OperationParamsMap["kalshi-historical-market-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  historicalMarkets(params?: OperationParamsMap["kalshi-historical-markets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  historicalTrades(params?: OperationParamsMap["kalshi-historical-trades"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  market(params: OperationParamsMap["kalshi-market"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketHistory(params: OperationParamsMap["kalshi-market-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketOrderbook(params: OperationParamsMap["kalshi-market-orderbook"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  markets(params?: OperationParamsMap["kalshi-markets"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketsHistory(params: OperationParamsMap["kalshi-markets-history"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  marketsOrderbooks(params: OperationParamsMap["kalshi-markets-orderbooks"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  series(params?: OperationParamsMap["kalshi-series"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seriesDetail(params: OperationParamsMap["kalshi-series-detail"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  trades(params?: OperationParamsMap["kalshi-trades"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  event(...args: OperationRequestArgs<"kalshi-event">): Promise<OperationResponseMap["kalshi-event"]>;
  eventHistory(...args: OperationRequestArgs<"kalshi-event-history">): Promise<OperationResponseMap["kalshi-event-history"]>;
  eventMetadata(...args: OperationRequestArgs<"kalshi-event-metadata">): Promise<OperationResponseMap["kalshi-event-metadata"]>;
  events(...args: OperationRequestArgs<"kalshi-events">): Promise<OperationResponseMap["kalshi-events"]>;
  multivariateEvents(...args: OperationRequestArgs<"kalshi-multivariate-events">): Promise<OperationResponseMap["kalshi-multivariate-events"]>;
  exchangeSchedule(...args: OperationRequestArgs<"kalshi-exchange-schedule">): Promise<OperationResponseMap["kalshi-exchange-schedule"]>;
  exchangeStatus(...args: OperationRequestArgs<"kalshi-exchange-status">): Promise<OperationResponseMap["kalshi-exchange-status"]>;
  historicalCutoff(...args: OperationRequestArgs<"kalshi-historical-cutoff">): Promise<OperationResponseMap["kalshi-historical-cutoff"]>;
  historicalMarket(...args: OperationRequestArgs<"kalshi-historical-market">): Promise<OperationResponseMap["kalshi-historical-market"]>;
  historicalMarketHistory(...args: OperationRequestArgs<"kalshi-historical-market-history">): Promise<OperationResponseMap["kalshi-historical-market-history"]>;
  historicalMarkets(...args: OperationRequestArgs<"kalshi-historical-markets">): Promise<OperationResponseMap["kalshi-historical-markets"]>;
  historicalTrades(...args: OperationRequestArgs<"kalshi-historical-trades">): Promise<OperationResponseMap["kalshi-historical-trades"]>;
  market(...args: OperationRequestArgs<"kalshi-market">): Promise<OperationResponseMap["kalshi-market"]>;
  marketHistory(...args: OperationRequestArgs<"kalshi-market-history">): Promise<OperationResponseMap["kalshi-market-history"]>;
  marketOrderbook(...args: OperationRequestArgs<"kalshi-market-orderbook">): Promise<OperationResponseMap["kalshi-market-orderbook"]>;
  markets(...args: OperationRequestArgs<"kalshi-markets">): Promise<OperationResponseMap["kalshi-markets"]>;
  marketsHistory(...args: OperationRequestArgs<"kalshi-markets-history">): Promise<OperationResponseMap["kalshi-markets-history"]>;
  marketsOrderbooks(...args: OperationRequestArgs<"kalshi-markets-orderbooks">): Promise<OperationResponseMap["kalshi-markets-orderbooks"]>;
  series(...args: OperationRequestArgs<"kalshi-series">): Promise<OperationResponseMap["kalshi-series"]>;
  seriesDetail(...args: OperationRequestArgs<"kalshi-series-detail">): Promise<OperationResponseMap["kalshi-series-detail"]>;
  trades(...args: OperationRequestArgs<"kalshi-trades">): Promise<OperationResponseMap["kalshi-trades"]>;
}
export { KalshiClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default KalshiClient;
