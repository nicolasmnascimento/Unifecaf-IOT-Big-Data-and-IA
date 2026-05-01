from sqlalchemy import create_engine
from sqlalchemy.engine import URL

DB_USER = "iot_user"
DB_PASS = "iot_pass"
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "iot_db"

def get_engine():
    url = URL.create(
        drivername="postgresql",
        username=DB_USER,
        password=DB_PASS,
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME
    )
    return create_engine(url)