<!--
File: SRS.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Formal requirements baseline
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Software Requirements Specification (SRS)

## 1. Purpose
Deliver a dealer-grade mobile inspection + valuation system with human-in-the-loop improvements, finance lens, and DMS-friendly exports.

## 2. Scope
- Intake inspections with guided photos and VIN capture.
- AI damage detection (dent, scratch, crack, chip, glass_shatter, tire_wear, stain_tear, rust, mold_mildew_odor, broken_missing_component/*, ac_inoperative).
- Manager review/approval; feedback events captured.
- Valuation engine with recon costs and local comps; finance/LTV view.
- Exports: PDF condition report, CSV/webhook to DMS/listings.
- Roles: Tech, Manager, GM, API service user.

## 3. Users
- **Primary:** lot techs, used-car managers/desk, buyers;  
- **Edge:** arbitration staff, wholesalers, auditors.

## 4. Functional Requirements (high level)
- FR-1: VIN decode (NHTSA vPIC + optional DataOne).
- FR-2: Guided capture with blur/brightness checks; required angles.
- FR-3: Run detectors; display findings with confidence.
- FR-4: Manager approve/correct/dismiss/add; notes.
- FR-5: Generate PDF report; store immutable artifact.
- FR-6: Valuation—base value + condition adjustments + recon band + liquidity.
- FR-7: Finance lens—LTV and payment bands.
- FR-8: Export CSV/webhooks (inventory/DMS + marketplaces).
- FR-9: RBAC, 2FA, audit log.
- FR-10: Feedback events → curated dataset → periodic retrain.

## 5. Non-Functional
- NFR-1: P95 mobile intake < 6 minutes/vehicle after training.
- NFR-2: Photo upload success > 99.5% with offline retry.
- NFR-3: Mean inference time per photo < 400ms (GPU) or < 1.2s (CPU).
- NFR-4: Availability 99.9% (managed), 99% (on-prem single node).
- NFR-5: Security: TLS 1.2+, encryption at rest, RBAC, audit logs.

## 6. Constraints
- DPPA: no owner PII from plates.  
- NICB VINCheck: human-limited, not for bulk.  
- Marketplace ToS for comps.

## 7. Data
See `/docs/data/ONTOLOGY.md` and `/docs/data/DATA_SCHEMA.md`.

## 8. Acceptance Criteria (MVP)
- Complete inspection → manager-approved report in < 10 minutes.
- Price suggestion produced with rationale and comps.
- Feedback events captured and visible in admin.
