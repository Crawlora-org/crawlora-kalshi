import { KalshiClient } from "../src/index.js";

const client = new KalshiClient({ apiKey: "test-key" });
void client.event({"event_ticker": "sample"});
void client.request("kalshi-event", {"event_ticker": "sample"});
const streamResponse: Promise<Response> = client.request("kalshi-event", {"event_ticker": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("kalshi-event", {"event_ticker": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.event({"event_ticker": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("kalshi-event", {"event_ticker": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("kalshi-event", {"event_ticker": "sample"}, { responseType: "text" });
void rawText;


void client.events();
void client.request("kalshi-events");
// @ts-expect-error The selected operation requires its documented params.
void client.event();
