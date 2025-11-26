# models.py
import os
import datetime
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Date
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv
from sqlalchemy import Column, Integer, String, Float, DateTime

load_dotenv()
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL, echo=True)
Session = sessionmaker(bind=engine)
session = Session()
Base = declarative_base()

class Underlying(Base):
    __tablename__ = "underlying"
    id = Column(Integer, primary_key=True)
    ticker = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    open = Column(Float)
    high = Column(Float)
    low = Column(Float)
    close = Column(Float)
    volume = Column(Integer)

class OptionChain(Base):
    __tablename__ = "option_chain"
    id = Column(Integer, primary_key=True)
    ticker = Column(String)
    expiration = Column(Date)
    strike = Column(Float)
    option_type = Column(String)
    bid = Column(Float)
    ask = Column(Float)
    mid = Column(Float)
    implied_vol = Column(Float)
    delta = Column(Float)
    gamma = Column(Float)
    theta = Column(Float)
    vega = Column(Float)
    oi = Column(Integer)
    volume = Column(Integer)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)


class VolFactor(Base):
    __tablename__ = 'vol_factor'
    id = Column(Integer, primary_key=True)
    symbol = Column(String)
    as_of = Column(DateTime)
    hv_30 = Column(Float)
    hv_60 = Column(Float)
    hv_90 = Column(Float)
    iv_mean = Column(Float)
    iv_skew = Column(Float)
    iv_10pct_skew = Column(Float)
    moneyness_avg = Column(Float)
    iv_rank = Column(Float)
    default=datetime.datetime.utcnow

# 自动建表
Base.metadata.create_all(engine)
