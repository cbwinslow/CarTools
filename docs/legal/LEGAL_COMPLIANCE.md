<!--
File: LEGAL_COMPLIANCE.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Legal constraints and policies
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Legal, Compliance & Restrictions

## Core Statutes (US)
- **DPPA**: No owner PII from license plates or DMV data except permitted uses. Design assumes vehicle-only data.
- **FCRA**: If using credit-like data for decisions, ensure permissible purpose and disclosures (we avoid consumer credit pulls).
- **GLBA/FTC Safeguards**: If handling finance-related customer info, implement safeguards, access controls, audits.
- **CCPA/CPRA (CA) & state privacy**: Right to know/delete; data mapping; DSR workflow.
- **Terms of Service**: Marketplaces/auctions often restrict scraping and redistribution—use licensed feeds or clear ToS.

## Data Sources (MVP)
- NHTSA (vPIC, recalls, complaints), EPA MPG — open data.
- Optional: MarketCheck/DataOne (commercial).

## Policies
- Data retention (18–36 months, dealer-configurable).
- No sale of data; single-tenant dealer buckets by default.
- Audit logging for all inspection edits and model promotions.

## Security Baseline
- TLS 1.2+, HSTS, AES-256 at rest (R2/MinIO); RBAC + TOTP 2FA for managers; signed URLs; CIS hardening for Ubuntu node.
