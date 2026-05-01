import pandas as pd
from sqlalchemy import create_engine, text

engine = create_engine(
    "postgresql+psycopg://iot_user:iot_pass@127.0.0.1:5433/iot_db"
)


CSV_PATH = "c:/iot/data/temperature.csv"

def load_data():
    print("📂 Lendo CSV...")

    df = pd.read_csv(CSV_PATH, encoding="latin1")  # evita erro com acento

    print("Colunas originais:", df.columns)

    # RENOMEAR COLUNAS
    df.rename(columns={
        "room_id/id": "device_id",
        "temp": "temperature",
        "noted_date": "timestamp"
    }, inplace=True)

    # Selecionar apenas as colunas necessárias
    df = df[["device_id", "temperature", "timestamp"]]

    # Converter tipos
    df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")
    df["temperature"] = pd.to_numeric(df["temperature"], errors="coerce")

    # Remover dados inválidos
    df.dropna(inplace=True)

    print("Dados tratados:")
    print(df.head())

    return df

def create_table():
    print("🧱 Criando tabela...")

    query = """
    CREATE TABLE IF NOT EXISTS temperature_readings (
        id SERIAL PRIMARY KEY,
        device_id VARCHAR(50),
        temperature FLOAT,
        timestamp TIMESTAMP
    );
    """

    with engine.connect() as conn:
        conn.execute(text(query))
        conn.commit()

def insert_data(df):
    print("📥 Inserindo dados...")
    df.to_sql("temperature_readings", engine, if_exists="append", index=False)

def run():
    create_table()
    df = load_data()
    insert_data(df)
    print("✅ Pipeline finalizado!")

if __name__ == "__main__":
    run()