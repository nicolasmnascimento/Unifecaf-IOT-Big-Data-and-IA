# 📊 Projeto IoT - Monitoramento de Temperatura

---

## 📌 Descrição do Projeto

Este projeto tem como objetivo realizar a ingestão, armazenamento e visualização de dados de temperatura provenientes de dispositivos IoT.

A solução implementa um pipeline completo de dados, incluindo:

* Coleta de dados via arquivo CSV
* Processamento com Python
* Armazenamento em banco PostgreSQL (via Docker)
* Visualização em dashboard interativo com Streamlit

---

##  Tecnologias Utilizadas

* Python 3.12
* PostgreSQL
* Docker e Docker Compose
* SQLAlchemy
* Pandas
* Streamlit

---

##  Configuração do Banco de Dados (Docker)

O banco PostgreSQL é executado em container Docker.

###  Subir o ambiente:

```bash
docker compose up -d
```

###  Parar o ambiente:

```bash
docker compose down
```

---

## ⚙️ Instalação do Projeto

### 1. Clonar o repositório

```bash
git clone <URL_DO_REPOSITORIO>
cd iot
```

---

### 2. Instalar dependências

```bash
pip install -r requirements.txt
```

*(ou manualmente)*

```bash
pip install pandas sqlalchemy psycopg streamlit
```

---

### 3. Executar o pipeline de dados

```bash
python src/ingest.py
```

Este script:

* Cria a tabela no banco
* Lê o CSV
* Insere os dados

---

##  Estrutura da Base de Dados

Tabela: `temperature_readings`

| Coluna      | Tipo      |
| ----------- | --------- |
| id          | integer   |
| device_id   | varchar   |
| temperature | float     |
| timestamp   | timestamp |

---

##  Análises SQL

Foram criadas views para análise dos dados:

* Média de temperatura por dispositivo
* Leituras por hora
* Temperatura máxima e mínima por dia
  
  <img width="750" height="802" alt="image" src="https://github.com/user-attachments/assets/fa5e7465-2948-4aca-b554-844aa846a3bb" />


---

##  Dashboard

O dashboard foi desenvolvido com Streamlit.

###  Executar:

```bash
streamlit run dashboard/dashboard.py
```

---

### 📊 Dashboard em execução

<img width="1912" height="914" alt="image" src="https://github.com/user-attachments/assets/653f8789-0f37-4df0-b279-d365144ad9a3" />

<img width="1912" height="914" alt="image" src="https://github.com/user-attachments/assets/8fbee5a5-fdd2-459e-b86a-5a42b0087885" />

---

---

## Estrutura do Projeto

```bash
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

## Resultados

O projeto permite:

* Ingestão automatizada de dados
* Armazenamento em banco relacional
* Consultas e análises com SQL
* Visualização simples e eficiente com dashboard

---

## Considerações Finais

Este projeto demonstra a aplicação prática de:

* Engenharia de Dados
* ETL (Extract, Transform, Load)
* Banco de Dados Relacional
* Visualização de Dados

---

## Autor

Nicolas Machado
