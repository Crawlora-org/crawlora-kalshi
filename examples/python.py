import os

from crawlora_kalshi import KalshiClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with KalshiClient(api_key=api_key) as client:
    events = client.events(limit=3)
    print('events', events)
    exchange_status = client.exchange_status()
    print('exchange_status', exchange_status)
