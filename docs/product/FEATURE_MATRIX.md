<!--
File: FEATURE_MATRIX.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Feature plan across releases
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Feature Matrix (MVP → v1.0)

| Module | MVP | v1.0 | Notes |
|---|---|---|---|
| VIN Decode (vPIC) | ✅ | ✅ | Add paid decoder for trims later |
| Guided Photo Capture | ✅ | ✅ | Blur/brightness checks, required angles |
| AI Damage Detection | ✅ (exterior core) | ✅ (rust/mold/broken) | YOLOv8/10; interior added in v1 |
| Manager Review + Feedback | ✅ | ✅ | Approve/correct/dismiss/add with notes |
| PDF Report | ✅ | ✅ | Dealer branding, QR, hash |
| Valuation Engine | ✅ (comp+rule) | ✅ (GBM + quantiles) | Local comps + condition penalties |
| Finance Lens (LTV/payment) | ✅ | ✅ | Rate sheets per lender |
| Exports (CSV/Webhooks) | ✅ | ✅ | DMS/listings; partner connectors later |
| Admin & RBAC | ✅ | ✅ | 2FA for manager/GM |
| Observability | ✅ | ✅ | Prometheus/Grafana; Sentry optional |
| Model Registry & Retrain | ✅ | ✅ | MLflow; nightly/weekly jobs |
| Mobile PWA | ✅ | ✅ | RN wrapper later |
