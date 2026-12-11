FROM python:3.11-slim
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /app
COPY src/ ./src/
COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt
ENTRYPOINT ["python", "/app/src/pipeline.py"]
