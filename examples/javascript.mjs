import { KalshiClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new KalshiClient({ apiKey });

  const events = await client.events({ limit: 3 });
  console.log("events", events);
  const exchangeStatus = await client.exchangeStatus({  });
  console.log("exchangeStatus", exchangeStatus);
