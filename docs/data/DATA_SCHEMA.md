<!--
File: DATA_SCHEMA.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Relational core schema
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Data Schema (Core Tables)

- **vehicles**(id uuid, vin, year, make, model, trim, source, created_at, status)
- **inspections**(id, vehicle_id, inspector_id, started_at, submitted_at, approved_by, approved_at, odometer, fuel_level, notes, report_url)
- **photos**(id, inspection_id, role, s3_url, exif jsonb, blur_score float, brightness float)
- **findings**(id, inspection_id, photo_id, type, subtype, severity, bbox jsonb, polygon jsonb, confidence float)
- **feedback_events**(id, inspection_id, photo_id, finding_id, action, label jsonb, note, actor_id, actor_role, created_at)
- **recon_items**(id, inspection_id, category, description, labor_hours, cost_low, cost_high, source)
- **valuations**(id, vehicle_id, base_value, adj_value, recon_low, recon_mid, recon_high, list_price_suggested, days_to_turn_est)
- **models**(id, version, type, metrics jsonb, dataset_version, stage, created_at)

Indexes: VIN unique; timeseries on created_at; GIN on jsonb for quick filters.
