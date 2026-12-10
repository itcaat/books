FROM python:3.12-slim
WORKDIR /app
COPY ops_assistant.py server.py documents.json release.json ./
USER 10001:10001
ENV PYTHONDONTWRITEBYTECODE=1
EXPOSE 8080
CMD ["python", "server.py", "--container-network"]
