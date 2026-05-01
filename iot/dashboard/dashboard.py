import streamlit as st
import pandas as pd
from sqlalchemy import create_engine

# conexão
engine = create_engine(
    "postgresql+psycopg://iot_user:iot_pass@127.0.0.1:5433/iot_db"
)

st.title("Dashboard de Temperatura")

# carregar dados
df = pd.read_sql("SELECT * FROM temperature_readings", engine)

# métricas básicas
st.subheader("Resumo")
st.write("Temperatura média:", round(df["temperature"].mean(), 2))
st.write("Temperatura máxima:", round(df["temperature"].max(), 2))
st.write("Temperatura mínima:", round(df["temperature"].min(), 2))

# gráfico simples por tempo
st.subheader("Temperatura ao longo do tempo")
df = df.sort_values("timestamp")
st.line_chart(df.set_index("timestamp")["temperature"])

# gráfico por dispositivo
st.subheader("Média por dispositivo")
df_device = pd.read_sql("SELECT * FROM avg_temp_por_dispositivo", engine)
st.bar_chart(df_device.set_index("device_id"))

# tabela
st.subheader("Dados")
st.dataframe(df)