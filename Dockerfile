# Usa uma versão leve do Python
FROM python:3.10-slim

# Define a pasta de trabalho dentro do container
WORKDIR /app

# Copia os arquivos do projeto para o container
COPY requirements.txt .
COPY scraper.py .
COPY api.py .

# Instala as dependências
RUN pip install --no-cache-dir -r requirements.txt

# Expõe a porta que a API vai usar
EXPOSE 8000

# Comando para rodar a API quando o container iniciar
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]
