# 📊 Projeto IoT - Monitoramento de Temperatura

## 📌 Descrição

Este projeto tem como objetivo realizar a ingestão, armazenamento e visualização de dados de temperatura provenientes de dispositivos IoT.

A solução foi construída utilizando um pipeline de dados com Python, banco de dados PostgreSQL em container Docker e visualização através de dashboard com Streamlit.

---

## 🚀 Tecnologias Utilizadas

* Python 3.12
* PostgreSQL
* Docker e Docker Compose
* SQLAlchemy
* Pandas
* Streamlit

---

## ⚙️ Estrutura do Projeto

```
iot/
│
├── data/
│   └── temperature.csv
│
├── src/
│   ├── db.py
│   └── ingest.py
│
├── dashboard/
│   └── dashboard.py
│
├── docker-compose.yml
└── README.md
```

---

## 🐳 Configuração do Banco (Docker)

O banco de dados PostgreSQL é executado via Docker.

### Subir o container:

```
docker compose up -d
```

### Parar o container:

```
docker compose down
```

---

## 🧱 Pipeline de Dados

O script `ingest.py` é responsável por:

* Criar a tabela `temperature_readings`
* Ler o arquivo CSV
* Inserir os dados no banco PostgreSQL

### Executar:

```
python src/ingest.py
```

---

## 🗄️ Estrutura da Tabela

Tabela: `temperature_readings`

| Coluna      | Tipo      |
| ----------- | --------- |
| id          | integer   |
| device_id   | varchar   |
| temperature | float     |
| timestamp   | timestamp |

---

## 📊 Análises SQL

Foram criadas views para análise dos dados:

* Média de temperatura por dispositivo
* Leituras por hora
* Temperatura máxima e mínima por dia

---

## 📈 Dashboard

O dashboard foi desenvolvido com Streamlit para visualização dos dados.

### Executar:

```
streamlit run dashboard/dashboard.py
```

### Funcionalidades:

* Visualização da temperatura ao longo do tempo
* Média de temperatura por dispositivo
* Estatísticas básicas (média, máximo e mínimo)
* Tabela de dados

---

## ✅ Resultados

O projeto permite:

* Ingestão automatizada de dados
* Armazenamento estruturado em banco relacional
* Análise de dados com SQL
* Visualização interativa com dashboard

---

## 📌 Considerações Finais

Este projeto demonstra a aplicação de conceitos de:

* Engenharia de dados
* Processamento de dados
* Banco de dados relacional
* Visualização de dados

---

## 👨‍💻 Autor

Desenvolvido por Nicolas Machado.

