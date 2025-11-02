FROM python:3.11-slim
WORKDIR /app
COPY backend/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY backend /app
ENV DATABASE_URL=postgresql+psycopg2://app:app@db:5432/assohub
ENV JWT_SECRET=devsecret
ENV MINIO_ENDPOINT=minio:9000
ENV MINIO_ACCESS_KEY=minio
ENV MINIO_SECRET_KEY=minio123
ENV MINIO_BUCKET=media
ENV REDIS_URL=redis://redis:6379/0
EXPOSE 8085
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8085"]
