<!--
File: ONTOLOGY.md
Date: 2025-09-22
Author: cbwinslow & GPT-5 Thinking (co-authored)
Summary: Standard labels for training & UX
Inputs: n/a
Outputs: n/a
Parameters: n/a
Modification Log:
  - 2025-09-22: initial creation
-->
# Ontology (Defect & Context Labels)

## Defect Types
- dent, scratch, crack, chip, glass_shatter
- tire_wear
- stain_tear
- rust (surface, perforation)
- mold_mildew_odor (odor_score 0–5)
- broken_missing_component/* (mirror, door_handle, wiper, lamp, grille, emblem, antenna)
- ac_inoperative (checklist/OBD)

## Severity
- minor, moderate, severe

## Panels (examples)
- HOOD, ROOF, TRUNK, DOOR_LF, DOOR_RF, DOOR_LR, DOOR_RR, FENDER_LF, FENDER_RF, QUARTER_LR, QUARTER_RR, BUMPER_F, BUMPER_R, WINDSHIELD, WHEEL_LF/RF/LR/RR.

## Evidence
- bbox/polygon (normalized), photo_id, confidence, notes.

## Feedback Actions
- approve, correct, dismiss, add.
