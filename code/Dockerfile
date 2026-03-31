FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

# 安装系统依赖（如需）
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
  && rm -rf /var/lib/apt/lists/*

# 复制后端与静态资源
COPY backend /app/backend
COPY viewer /app/viewer
COPY data /app/data

RUN pip install -r /app/backend/requirements.txt

EXPOSE 8000

# 使用 gunicorn + uvicorn worker（单进程、多异步 worker）
ENV GUNICORN_CMD_ARGS="--bind=0.0.0.0:8000 --workers=1 --worker-class=uvicorn.workers.UvicornWorker --threads=1 --timeout=60 --keep-alive=30"
CMD ["gunicorn", "backend.app.main:app"]


