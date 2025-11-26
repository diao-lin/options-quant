import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.exc import OperationalError

# ---- 读取 .env ----
load_dotenv()
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")

print("读取到的数据库配置：")
print(f"DB_USER={DB_USER}")
print(f"DB_PASSWORD={'***' if DB_PASSWORD else None}")
print(f"DB_HOST={DB_HOST}")
print(f"DB_PORT={DB_PORT}")
print(f"DB_NAME={DB_NAME}")
print("------")

# ---- 生成连接 URL ----
DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"
print(f"尝试连接数据库: {DATABASE_URL}")

try:
    engine = create_engine(DATABASE_URL)
    conn = engine.connect()
    print("✅ 数据库连接成功！")
    conn.close()
except OperationalError as e:
    print("❌ 数据库连接失败！")
    print("错误信息：", e)
except Exception as e:
    print("❌ 其他错误：", e)
