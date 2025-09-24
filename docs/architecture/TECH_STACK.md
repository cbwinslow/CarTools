<!--
File: TECH_STACK.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Selected technologies and rationale
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Tech Stack (MVP → v1)

## Frontend
- **PWA (React/Next.js + TypeScript + Tailwind)** — mobile-first; offline cache; camera UX.
- React Native shell (Expo) later for barcode/VIN scanning optimizations.

## Backend
- **FastAPI (Python 3.11+)** — REST + WebSockets (progress), Pydantic v2 schemas.
- **Celery + Redis** — async inference, PDF generation, dataset curation.

## Data & Storage
- **Supabase (managed Postgres + Auth + Storage)** *or* **Postgres + Keycloak + MinIO** self-hosted.
- **Cloudflare R2** for images in prod; **MinIO** locally.
- **MLflow** for model registry/artifacts; **YOLOv8/10** for detectors.

## Observability
- **OpenTelemetry** traces/metrics/logs → **Prometheus + Grafana** dashboards.
- **Sentry** (optional) for app errors.

## DevOps
- **Docker/Compose** for MVP; **Helm/K8s** for scale-out.
- IaC: **Ansible** for R720 provisioning; **Terraform** (optional) for cloud resources.

## Security
- OAuth2/JWT with refresh; TOTP 2FA for manager roles; RBAC.
- Secrets: **Cloudflare Secrets** / **Bitwarden CLI** / **.env via chezmoi** (dev).
