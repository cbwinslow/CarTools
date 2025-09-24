<!--
File: README.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Project overview and decisions
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# AutoInspect & Valuation — Planning

Dealer-grade mobile inspection + AI damage detection + condition-aware valuation (KBB alternative for independents), with finance lens and DMS-friendly exports.

**Status:** Planning phase (documents + folders prepared)  
**Owner:** cbwinslow (blaine.winslow@gmail.com)  
**Domains:** cloudcurio.cc (primary), opendiscourse.net (secondary)

## Quick Pitch
- Mobile/PWA inspection with guided photos, VIN decode, AI damage detection (incl. rust/mold/broken components).
- Manager review -> feedback events -> continuous model improvements.
- Valuation engine uses local comps + condition penalties + recon cost + finance/LTV lens.
- Month-to-month pricing; easy CSV/webhook integrations; no DMS rip-and-replace.

## Decision: Runtime & Platform
- **Containers first (Docker + Compose)** for speed and reproducibility. Optional **Kubernetes** later.
- **Storage/Auth:** Supabase (managed) for MVP OR self-hosted Postgres + Keycloak for on-prem. We support both (config flag).
- **Images:** Cloudflare R2 (prod) | MinIO (local). CDN via Cloudflare.  
- **Deployment targets:** Cloudflare, or Dell R720 Ubuntu (ZeroTier reachable).

See `/docs/architecture/TECH_STACK.md` and `/docs/devops/DEPLOYMENT.md`.
