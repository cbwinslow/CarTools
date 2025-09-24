<!--
File: SECURITY.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: AppSec baseline & controls
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Security Plan

- RBAC roles: TECH, MANAGER, GM, SERVICE (API).
- Auth: OAuth2/JWT + refresh, passwordless email (Supabase) or OIDC (Keycloak); TOTP 2FA for MANAGER/GM.
- Secrets: .env (dev) via chezmoi; Bitwarden CLI; Cloudflare secrets (prod).
- Data: single-tenant buckets; object-level encryption; presigned URLs.
- Network: R720 hardened (UFW, fail2ban), Cloudflare Tunnel/ZeroTier access, restricted admin surface.
- Logging: structured JSON; audit trail for feedback events & model promotion.

Threats considered: auth bypass, IDOR, object-store leakage, prompt injection in CV pipeline (sanitized), SSRF in webhook endpoints.
