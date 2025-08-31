FROM python:3.9-slim

# Definir diretório de trabalho
WORKDIR /app

# Copiar arquivos do projeto
COPY main.py .
COPY models/ ./models/
COPY views/ ./views/
COPY controllers/ ./controllers/

# Criar diretório para análise (opcional)
RUN mkdir -p /data

# Comando padrão
ENTRYPOINT ["python", "main.py"]