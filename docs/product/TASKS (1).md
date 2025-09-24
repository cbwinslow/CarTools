<!--
File: TASKS.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Prioritized backlog
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Tasks / Backlog (Prioritized)

## P0 — Foundations
- [ ] Repo init, CI (lint/test), pre-commit, typed checks (mypy).
- [ ] FastAPI skeleton + health checks + auth (JWT) + RBAC.
- [ ] S3 presign service (MinIO local, R2 prod).

## P1 — Capture & Detection
- [ ] PWA camera flow with required-angle checklist.
- [ ] VIN scan (barcode + OCR fallback).
- [ ] Inference service (YOLO) + mock until weights ready.

## P2 — Review & Reports
- [ ] Findings UI (approve/correct/dismiss/add).
- [ ] FeedbackEvents endpoint + Celery curation.
- [ ] PDF report generator.

## P3 — Valuation
- [ ] Base comps fetcher + local cache.
- [ ] Rule penalties → GBM model (quantile).
- [ ] Finance lens w/ lender sheets.

## P4 — Ops & Security
- [ ] MLflow + model promote/rollback.
- [ ] Prometheus/Grafana dashboards.
- [ ] SSO/2FA for manager roles.

## Nice-to-haves
- [ ] Tire depth heuristics; odor slider.
- [ ] Listing photo order optimizer + copywriter.
