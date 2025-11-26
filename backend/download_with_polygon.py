# download_with_polygon.py
import os
import time
import datetime
import pandas as pd
from polygon import RESTClient
from models import Session, Underlying, OptionChain, VolFactor

API_KEY = os.getenv("wKAanxYzOqmW6pHTMpHsqpzDCQV9pG5d")  # 或者直接写 key
client = RESTClient(API_KEY)
db = Session()

def fetch_underlying_history(symbol: str, from_dt: str, to_dt: str):
    # polygon 的 aggregates（agg）接口获取股票 OHLCV
    bars = client.get_aggs(symbol, 1, "day", from_dt, to_dt, adjusted=True)
    rows = []
    for b in bars:
        rows.append({
            "ticker": symbol,
            "timestamp": datetime.datetime.utcfromtimestamp(b.t / 1000),
            "open": b.o,
            "high": b.h,
            "low": b.l,
            "close": b.c,
            "volume": b.v
        })
    return pd.DataFrame(rows)

def fetch_option_chain(symbol: str):
    # 获取当前 option chain list
    resp = client.get_option_chain(symbol)  # polygon-python client 方法
    return resp  # list of contract dicts

def save_underlying(df: pd.DataFrame):
    for _, r in df.iterrows():
        db.add(Underlying(
            ticker = r["ticker"],
            timestamp = r["timestamp"],
            open = r["open"],
            high = r["high"],
            low = r["low"],
            close = r["close"],
            volume = int(r["volume"])
        ))
    db.commit()

def save_option_chain(symbol: str, contracts: list):
    now = datetime.datetime.utcnow()
    for c in contracts:
        db.add(OptionChain(
            ticker = symbol,
            expiration = datetime.datetime.fromtimestamp(c["expiration"]/1000).date(),
            strike = c.get("strike_price"),
            option_type = c.get("option_type"),
            bid = c.get("bid"),
            ask = c.get("ask"),
            mid = (c.get("bid") + c.get("ask"))/2 if c.get("bid") and c.get("ask") else None,
            implied_vol = c.get("implied_volatility"),
            oi = c.get("open_interest"),
            volume = c.get("volume"),
            timestamp = now
        ))
    db.commit()

def compute_and_save_volfactor(symbol: str, hist_df: pd.DataFrame, opt_contracts: list):
    # 计算 IV 平均、历史波动 HV 等，并保存到 VolFactor
    # 示意：你可以基于 opt_contracts 和 hist_df 做计算
    vf = VolFactor(
        symbol = symbol,
        as_of = datetime.datetime.utcnow(),
        hv_30 = ...,  # 你原来计算 HV 的逻辑
        hv_60 = ...,
        hv_90 = ...,
        iv_mean = ...,
        iv_skew = ...,
        iv_10pct_skew = ...,
        moneyness_avg = ...,
        iv_rank = ...,
    )
    db.add(vf)
    db.commit()

def run(symbols: list, start: str, end: str):
    for s in symbols:
        print("Fetching price history for", s)
        hist = fetch_underlying_history(s, start, end)
        if not hist.empty:
            save_underlying(hist)

        print("Fetching option chain for", s)
        chain = fetch_option_chain(s)
        if chain:
            save_option_chain(s, chain)

        # 如果你想计算 vol factor，需要你把 opt_contracts 转 DataFrame／结构，再调用计算
        # compute_and_save_volfactor(s, hist, chain)

        time.sleep(1)  # 避免过快调用

if __name__ == "__main__":
    syms = ["AAPL", "MSFT"]
    run(syms, "2023-01-01", "2025-11-26")
