FROM python:3.9-slim
WORKDIR /app
COPY server.py .
# O Shadowsocks precisa de acesso direto à rede
EXPOSE 10000
CMD ["python", "server.py"]
