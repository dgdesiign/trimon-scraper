# 🕸️ Trimon Data Scraper & API

Projeto desenvolvido como demonstração de habilidades para a vaga de **Desenvolvedor Backend Júnior**. Trata-se de um pipeline de dados ponta a ponta: realiza raspagem assíncrona, armazena em banco de dados relacional (evitando duplicidade com regras de upsert) e expõe os dados via REST API.

## 🚀 Tecnologias Utilizadas
* **Python 3.10+**
* **Coleta de Dados:** `httpx` (Assíncrono) e `BeautifulSoup4`
* **Banco de Dados:** `SQLAlchemy` (ORM) e `SQLite`
* **API:** `FastAPI` e `Uvicorn`
* **Infraestrutura:** `Docker` e `Git`

## ⚙️ Diferenciais Técnicos Implementados
1. **Performance Assíncrona (`asyncio`):** Uso de requests simultâneos para coleta rápida de múltiplas páginas.
2. **Tratamento de Dados:** Regras de negócio no ORM para impedir a inserção de registros duplicados no banco.
3. **Containerização:** Projeto pronto para rodar via Docker.

## 🛠️ Como rodar o projeto localmente

### Opção 1: Via Docker (Recomendado)
```bash
docker build -t trimon-api .
docker run -p 8000:8000 trimon-api

python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Para rodar a coleta de dados:
python scraper.py

# Para subir a API:
uvicorn api:app --reload

A API ficará disponível em http://localhost:8000/livros.
