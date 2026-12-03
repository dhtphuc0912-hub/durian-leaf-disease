import os
import urllib.parse

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Cấu hình đọc từ biến môi trường, không viết cứng trong code.
# Đặt biến trước khi chạy, ví dụ (PowerShell):
#   $env:DB_SERVER   = ".\SQLEXPRESS01"
#   $env:DB_NAME     = "SauRieng"
#   $env:DB_USER     = "sa"
#   $env:DB_PASSWORD = "<mật khẩu SQL Server>"
# Nếu không đặt DB_USER, ứng dụng dùng Windows Authentication.
SERVER_NAME = os.environ.get("DB_SERVER", r".\SQLEXPRESS01")
DATABASE_NAME = os.environ.get("DB_NAME", "SauRieng")
DB_USER = os.environ.get("DB_USER", "")
DB_PASSWORD = os.environ.get("DB_PASSWORD", "")

_conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    f"SERVER={SERVER_NAME};"
    f"DATABASE={DATABASE_NAME};"
)
if DB_USER:
    _conn_str += f"UID={DB_USER};PWD={DB_PASSWORD};"
else:
    _conn_str += "Trusted_Connection=yes;"
_conn_str += "TrustServerCertificate=yes;"

params = urllib.parse.quote_plus(_conn_str)

SQLALCHEMY_DATABASE_URL = f"mssql+pyodbc:///?odbc_connect={params}"

engine = create_engine(SQLALCHEMY_DATABASE_URL, fast_executemany=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()