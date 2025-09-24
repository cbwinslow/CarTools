<!--
File: DEPLOYMENT.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: How we ship this
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Deployment

## Option A — Dell R720 (Ubuntu) via Docker Compose (Recommended MVP)
- Prereqs: Docker, Docker Compose, NVIDIA drivers (if GPU), ZeroTier joined.
- Services: api, web, redis, celery, mlflow, minio, postgres (or supabase remote), prometheus, grafana, traefik (reverse proxy).

## Option B — Cloud (Cloudflare R2 + Tunnel)
- Keep compute on R720, use Cloudflare Tunnel + R2 for storage & CDN.
- Later: move compute to K8s if needed.

## Environments
- local → staging → prod
- Config via .env files (12-factor); secrets mounted at runtime.

## Supabase vs Self-host
- **MVP**: Supabase managed for speed (Auth, Postgres, Storage/edge functions).  
- **On-Prem**: Postgres + Keycloak + MinIO equivalent; toggle via ENV `PLATFORM_MODE=managed|selfhost`.
