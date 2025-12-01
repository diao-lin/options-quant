# download_prices.py
import time
import datetime
import pandas as pd
from polygon import RESTClient
from models import Session, Underlying  # <-- 确保路径正确

# 这里直接写你的 API Key（先跑通再说安全）
API_KEY = "wKAanxYzOqmW6pHTMpHsqpzDCQV9pG5d"
client = RESTClient(API_KEY)

db = Session()

def fetch_underlying_history(symbol: str, start: str, end: str):
    bars = client.list_aggs(
        ticker=symbol,
        multiplier=1,
        timespan="day",
        from_=start,
        to=end,
        adjusted=True
    )
    
    rows = []
    for b in bars:
        rows.append({
            "ticker": symbol,
            "timestamp": datetime.datetime.utcfromtimestamp(b.timestamp / 1000),
            "open": b.open,
            "high": b.high,
            "low": b.low,
            "close": b.close,
            "volume": b.volume
        })
    return pd.DataFrame(rows)

def save_underlying(df: pd.DataFrame):
    count = 0
    for _, r in df.iterrows():
        db.add(Underlying(
            ticker=r["ticker"],
            timestamp=r["timestamp"],
            open=r["open"],
            high=r["high"],
            low=r["low"],
            close=r["close"],
            volume=int(r["volume"])
        ))
        count += 1
    db.commit()
    print(f"Saved {count} rows → DB")

def run(symbols, start, end):
    for s in symbols:
        print(f"\nFetching OHLCV for {s}")
        df = fetch_underlying_history(s, start, end)
        print(f"Got {len(df)} rows")
        if not df.empty:
            save_underlying(df)
        time.sleep(1)

if __name__ == "__main__":
    symbols = ["AAPL"]
    run(symbols, "2023-01-01", "2025-11-26")
    print("\n🎉 Done!")
