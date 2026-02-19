FROM python:3.9-slim

WORKDIR /app

# Copia o script para dentro do container
COPY server.py .

# Define que o Python não deve criar arquivos de cache (.pyc)
ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

# Comando para rodar
CMD ["python", "server.py"]
