# main.py
from fastapi import FastAPI
from models import Session, VolFactor

# 创建 FastAPI app
app = FastAPI()

# 创建数据库 session
session = Session()

@app.get("/")
def root():
    return {"status": "ok", "message": "VolFactor API running"}

@app.get("/volfactor/{symbol}")
def get_latest_volfactor(symbol: str):
    """
    查询指定标的最新的波动率因子数据
    """
    vf = session.query(VolFactor)\
        .filter_by(symbol=symbol.upper())\
        .order_by(VolFactor.as_of.desc())\
        .first()
    
    if vf:
        return {
            "symbol": vf.symbol,
            "as_of": vf.as_of,
            "hv_30": vf.hv_30,
            "hv_60": vf.hv_60,
            "hv_90": vf.hv_90,
            "iv_mean": vf.iv_mean,
            "iv_skew": vf.iv_skew,
            "iv_10pct_skew": vf.iv_10pct_skew,
            "moneyness_avg": vf.moneyness_avg,
            "iv_rank": vf.iv_rank
        }
    else:
        return {"error": "No data found for symbol"}
