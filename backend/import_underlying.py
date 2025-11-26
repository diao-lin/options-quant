import time
import random
import yfinance as yf
import datetime

ticker = yf.Ticker("AAPL")
start = datetime.date(2015, 1, 1)
end = datetime.date(2015, 12, 31)
delta = datetime.timedelta(days=1)  # 单日抓取

current = start
while current <= end:
    next_day = current + delta
    try:
        print(f"抓取 {current} 的数据...")
        hist = ticker.history(start=current, end=next_day)
        print(hist)
    except Exception as e:
        print(f"抓取失败: {e}, 重试中...")
        time.sleep(5)
        continue
    time.sleep(random.randint(5, 10))  # 延时，降低封禁风险
    current = next_day
