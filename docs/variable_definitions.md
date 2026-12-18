---
title: "HEARTLAND Protocol — REDCap Variable Definitions"
subtitle: "Codebook for `heartland_data_dictionary.csv` (v1.0.2)"
author: "Vicky Muller Ferreira, MD"
date: "18 December 2026 · Working notes for the 27 August 2026 dictionary"
---

# Overview

**Research dictionary under review.** The published v1.0.2 PDF remains historical. Use this guide only for synthetic field inspection. See [site coverage](site_coverage.md) for separate shift and handoff evidence. The CSV is authoritative for source labels and bounds. Clinical content and REDCap import behavior require independent review.

These notes describe the five research forms and the fields that need review before any test import.

Inspect the [source dictionary](../instruments/heartland_data_dictionary.csv) alongside these notes.

The proposed cutoffs and weights reference the historical v3.3 toolkit. Verify each calculation in the designated synthetic test project before inferring equivalence.

---

# Form 1 — Enrollment (`enrollment`)

| Variable | Type | Range | Definition | Ref |
|-|-|-|-|-|
| `record_id` | auto | integer | REDCap record identifier, auto-assigned on import | — |
| `enr_date` | date | YYYY-MM-DD | Date patient was enrolled in the HEARTLAND cohort | Module 1 |
| `consent_date` | date | YYYY-MM-DD | Date of signed informed consent | Module 1 |
| `facility_name` | text | free text (PHI if site is identifiable) | Enrolling facility | Module 2 |
| `facility_cah` | yesno | Y / N | Designated Critical Access Hospital (CMS CAH program) | Module 2 |
| `facility_tier` | radio | 1 / 2 / 3 | Single resource profile with historical labels. Keep task coverage separate. Missing evidence remains unresolved. | Protocol Table 2 |
| `state` | text | 2-letter US state | Facility US state code | Module 2 |
| `county_fips` | text | 5-digit | County FIPS code for geographic analysis | Module 2 |
| `rural_urban` | radio | 1-4 | USDA Rural-Urban Commuting Area category collapsed to Metro / Micro / Small-town / Rural | Module 2 |
| `age` | integer | 18-110 years | Age in completed years at enrollment | Demographics |
| `sex` | radio | Male / Female / Other | Sex at birth as documented in the medical record | Demographics |
| `race` | checkbox | NIH categories | Race — check all that apply (NIH categories) | Demographics |
| `ethnicity` | radio | Hispanic / Not / Unknown | Ethnicity per NIH categories | Demographics |

---

# Form 2 — Baseline Assessment (`baseline`)

This form captures the **10 HEARTLAND Risk Variables** (Protocol v3.3 Table 1). The risk score is **0-18 points weighted** (not a simple binary sum). The proposed risk bands are low 0–4, moderate 5–8 and high ≥9. They do not determine site capacity. Test incomplete inputs separately and withhold interpretation when required inputs are missing.

## Risk variables (10)

| Variable | Rule → Points |
|-|-|
| `age` (from enrollment) | +2 if ≥75 |
| `bl_prior_hf_hosp_6mo` | +3 if prior HF hospitalization within last 6 months |
| `bl_egfr` | +2 if <45 mL/min/1.73 m² |
| `bl_np_type` + `bl_np_value` | +2 if BNP ≥500 OR NT-proBNP ≥1500 pg/mL |
| `bl_sbp_admit` | +2 if admission systolic BP <100 mmHg |
| `bl_diabetes` | +1 if diabetes mellitus |
| `bl_lvef_pct` | +2 if LVEF <30% |
| `bl_ckm_stage` | +2 if AHA CKM Stage 3 or 4 |
| `bl_distance_cardio_mi` | +1 if distance to nearest cardiologist >50 miles |
| `bl_social_support_limited` | +1 if lives alone OR limited social support |

## Calculated fields

- `bl_risk_score` (calc, 0-18): weighted sum using the REDCap formula embedded in the data dictionary.
- `bl_risk_tier` (text + `@CALCTEXT`): `"low"` if <5, `"moderate"` if 5-8, `"high"` if ≥9.

## Supporting baseline fields

| Variable | Definition |
|-|-|
| `bl_lvef_category` | HFrEF (≤40%) / HFmrEF (41-49%) / HFpEF (≥50%) — drives GDMT branching |
| `bl_enrichd_score` | Optional ESSI field on hold. The CSV validation bounds are 8–40 and its note refers to 7–35. Do not infer a cutoff or derive the separate social support response. |
| `bl_pro_consent` | Gate for KCCQ-12 fields on monthly follow-up and outcomes forms |

---

# Form 3 — GDMT Status (`gdmt_status`)

Captures current heart-failure guideline-directed medical therapy. For HFrEF, the four foundational classes (Protocol Module 4): RAS inhibitor (preferably ARNI), beta-blocker, MRA, SGLT2 inhibitor. HFpEF-specific fields branch on `bl_lvef_category = HFpEF`.

## RAS inhibitor (`gdmt_arni_acei_arb_*`)
Drug, total daily dose, target field and start date. Check branching for a selection of None or a missing answer. Hold the combination-product example in `gdmt_arni_acei_arb_target` until reviewers resolve component, units and frequency.

## Beta-blocker (`gdmt_bb_*`)
Drug, total daily dose, target field and start date. Historical examples are research metadata.

## MRA (`gdmt_mra_*`)
Drug, total daily dose, target field and start date. The selection list does not establish clinical eligibility.

## SGLT2 inhibitor (`gdmt_sglt2_*`)
Drug, daily dose and start date. No target field is present for this class.

## HFpEF-specific
- `gdmt_hfpef_glp1`: GLP-1 RA prescription indicator. Test the LVEF category branch independently.

## Summary
- `gdmt_classes_count` (calc, 0-4): number of the four HFrEF classes currently prescribed (non-zero drug selected).
- `gdmt_generic_bridge`: historical yes/no generic bridge indicator. Verify access separately.
- `gdmt_init_tier`: historical strategy labels only. Do not map from `facility_tier`, prescribe by resource profile or use a class count to establish adequacy.

---

# Form 4 — Monthly Follow-up (`monthly_followup`, repeating instrument, months 1-12)

## Encounter metadata
| Variable | Definition |
|-|-|
| `mo_event_number` | 1-12 — month number |
| `mo_date` | Visit / contact date |
| `mo_track` | A (digital) or B (paper and phone) for this monthly record. The field alone cannot show contact, agreement or backup coverage. |

## Vitals (all tracks)
`mo_weight_lb` (50-600), `mo_sbp` (60-250), `mo_dbp` (30-150), `mo_hr` (30-200), `mo_spo2` (50-100).

## Labs (optional — "if available")
`mo_egfr`, `mo_k` (K⁺ mEq/L), `mo_bnp` are optional research fields. Missing entries do not establish normal results or remove clinical monitoring requirements.

## GDMT & events
- `mo_gdmt_change` (Y/N): any change this month (titration, discontinuation, new agent).
- `mo_gdmt_change_notes`: free text, gated by `mo_gdmt_change = 1`.
- `mo_red_flag_count`: count of red-flag events.
- `mo_red_flag_types` (checkbox, gated if count > 0): weight gain, orthopnea, PND, edema, syncope, angina, arrhythmia, other.
- `mo_hosp_any`, `mo_hosp_hf` (gated on any=Y), `mo_ed_any`, `mo_ed_hf` (gated on any=Y).

## Patient-reported outcomes (consent-gated)
`mo_kccq12_score` (0-100): site-computed KCCQ-12 summary score. Shown only when `bl_pro_consent = Yes`. The template does not reproduce KCCQ-12 questions or scoring instructions; sites must obtain and administer any required licensed instrument separately.

---

# Form 5 — Outcomes at 12 Months (`outcomes_12mo`)

## Primary endpoint
- `out_vital_status`: Alive / Deceased / Lost to follow-up.

## Secondary endpoints
| Variable | Definition |
|-|-|
| `out_death_date` | Date of death (if deceased) |
| `out_death_cardiovascular` | Cardiovascular cause of death (Y/N) |
| `out_hf_hosp_count` | HF hospitalizations in 12 months |
| `out_hf_ed_count` | HF-related ED visits in 12 months |
| `out_days_alive_oh` | Days alive and out of hospital (0-365) |
| `out_gdmt_optimized` | Y if ≥3 HFrEF classes at target dose at 12 months |
| `out_kccq12_12mo` | KCCQ-12 at 12 months (consent-gated) |

---

# Branching logic summary

| Condition | Fields gated |
|-|-|
| `bl_lvef_category = "HFpEF"` | `gdmt_hfpef_glp1` |
| `bl_pro_consent = 1` | `mo_kccq12_score`, `out_kccq12_12mo` |
| `mo_gdmt_change = 1` | `mo_gdmt_change_notes` |
| `mo_red_flag_count > 0` | `mo_red_flag_types` |
| `mo_hosp_any = 1` | `mo_hosp_hf` |
| `mo_ed_any = 1` | `mo_ed_hf` |
| `out_vital_status = 2` | `out_death_date`, `out_death_cardiovascular` |
| Drug selector ≠ `0 (None)` | Associated dose / target / start-date fields per class |

# Calculated fields summary

| Variable | Formula source |
|-|-|
| `bl_risk_score` | Sum of 10 weighted indicator rules (Protocol Table 1) |
| `bl_risk_tier` | `@CALCTEXT` over `bl_risk_score`: <5 low / 5-8 moderate / ≥9 high |
| `gdmt_classes_count` | Count of non-None drug selections across RAS / BB / MRA / SGLT2 |

---

# Data-integrity notes

- Field names follow REDCap conventions (lowercase, underscores, <=26 chars).
- All eight full-date fields and `facility_name` are marked as identifiers in the REDCap data dictionary; local sites remain responsible for their own HIPAA/IRB privacy configuration.
- The `record_id` column is REDCap's mandatory primary key.
- Repeating instrument (`monthly_followup`) must be enabled in the target project's Project Setup after import.
- Sample data in `examples/sample_data.csv` is fully synthetic (no real patients).

# References

- Ferreira VM. *HEARTLAND Protocol: A Tiered Clinical Implementation Toolkit for Primary Care-Led Heart Failure Management in Rural and Resource-Limited Settings.* Cureus. 2026;18(3):e104817. DOI 10.7759/cureus.104817.
- Mitchell PH, Powell L, Blumenthal J, et al. *A short social support measure for patients recovering from myocardial infarction: the ENRICHD Social Support Inventory.* J Cardiopulm Rehabil. 2003;23(6):398-403.
- Solomon SD, et al. *Finerenone in HFpEF* (FINEARTS-HF). N Engl J Med. 2024.
- Mebazaa A, et al. *Safety, tolerability and efficacy of up-titration of guideline-directed medical therapies for acute heart failure* (STRONG-HF). Lancet. 2022;400:1938-52.
