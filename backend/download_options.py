# download_free_data.py
import datetime, time
from massive import RESTClient
from models import Session, Underlying, OptionChain  # ORM 模型

API_KEY = "wKAanxYzOqmW6pHTMpHsqpzDCQV9pG5d"
SYMBOLS = ["AAPL", "MSFT"]
START_DATE = "2023-01-01"
END_DATE = "2025-11-28"

client = RESTClient(API_KEY)
db = Session()


def fetch_and_save_stock_history(symbol: str, start: str, end: str):
    print(f"Fetching stock history for {symbol}")
    try:
        bars = client.get_aggregates(symbol, 1, "day", start, end, adjusted=True)
    except Exception as e:
        print(f"Error fetching stock history for {symbol}: {e}")
        return

    saved = 0
    for b in bars:
        ts = datetime.datetime.utcfromtimestamp(b.t / 1000)
        db.add(Underlying(
            ticker=symbol,
            timestamp=ts,
            open=b.o,
            high=b.h,
            low=b.l,
            close=b.c,
            volume=int(b.v)
        ))
        saved += 1

    db.commit()
    print(f"Saved {saved} stock rows for {symbol}")


def fetch_and_save_option_list(symbol: str):
    print(f"Fetching option contracts list for {symbol}")
    try:
        contracts = list(client.list_options_contracts(symbol))
    except Exception as e:
        print(f"Error fetching option list for {symbol}: {e}")
        return

    saved = 0
    now = datetime.datetime.utcnow()

    for c in contracts:
        db.add(OptionChain(
            ticker=symbol,
            option_symbol=c.ticker,
            expiration=datetime.datetime.fromisoformat(c.expiration_date).date(),
            strike=c.strike_price,
            option_type=c.contract_type,
            bid=None,
            ask=None,
            mid=None,
            implied_vol=None,
            oi=None,
            volume=None,
            timestamp=now
        ))
        saved += 1

    db.commit()
    print(f"Saved {saved} option contracts for {symbol}")


def run(symbols):
    for sym in symbols:
        fetch_and_save_stock_history(sym, START_DATE, END_DATE)
        time.sleep(1)  # 防止请求太快
        fetch_and_save_option_list(sym)
        time.sleep(1)


if __name__ == "__main__":
    run(SYMBOLS)
    print("Done")
