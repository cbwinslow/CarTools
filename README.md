<!--
File: README.md
Date: 2025-09-23
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Scaffold overview & quickstart
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-23: initial creation
-->
# AutoInspect & Valuation — MVP Scaffold

Run FastAPI + Celery + Postgres + MinIO + MLflow + Redis + Next.js via Docker Compose.

## Quickstart
```bash
cp .env.example .env
docker compose -f project/infra/compose/docker-compose.yml up -d --build
# API: http://localhost:8000/docs
# Web: http://localhost:3000
# MinIO Console: http://localhost:9001 (minio/minio12345)
# MLflow: http://localhost:5050
```
