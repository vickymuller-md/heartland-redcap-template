---
title: "HEARTLAND Protocol — Suggested Validation Study Design"
subtitle: "Historical research concept with open design questions"
author: "Vicky Muller Ferreira, MD"
date: "18 December 2026 · Review of the 16 April 2026 concept"
---

# 1. Purpose

**Design review · 18 December 2026.** This 2026 concept predates the implementation toolkit v3.5.0-rc.1. Its proposed 12-month cohort asks a different question from the [day-90 feasibility review](site_coverage.md). The score remains unvalidated. The template has unresolved source issues and its target import is untested. This document authorizes no recruitment, data collection or patient use.

The site would need a reviewed study protocol, subject protections, a prespecified analysis plan and appropriate institutional determinations. The planning examples below are subject to revision.

# 2. Primary objective

To prospectively evaluate whether the HEARTLAND Risk Tier classification at baseline (low / moderate / high) discriminates 12-month all-cause mortality in adults with heart failure managed in rural or resource-limited US settings.

## Secondary objectives

1. Estimate risk-group outcome frequencies and uncertainty for a specified cohort, index time, endpoint and horizon.
2. Describe treatment trajectories by risk band alongside separately verified resource profiles and actual task coverage.
3. Describe days alive and out of hospital by risk band.
4. Explore monitoring routes and changes in access. Account for selection effects before interpreting any differences.

# 3. Design

- **Type:** Prospective observational cohort, multi-site, single-arm.
- **Setting:** Critical Access Hospitals, rural health clinics, or primary-care-led HF programs in the continental US.
- **Follow-up:** 12 months per participant.
- **Data platform:** An approved institutional system following separate import, precision, branching and field validation.
- **Registration:** Determine applicable registration and reporting requirements before enrollment.

---

# 4. Participants

## Inclusion criteria
1. Adults aged ≥18 years with a defined index discharge and clear admission measurement windows. A distinct ambulatory population requires a separate design. Do not substitute later clinic measurements for admission variables.
2. Documented heart failure (ICD-10 I50.x) with LVEF measured within 12 months of enrollment.
3. Receives primary-care-led or community-based HF management (not continuously followed by a cardiologist).
4. Provides written informed consent.

## Exclusion criteria
1. Enrolled in an interventional trial that forbids protocol-driven monitoring.
2. Life expectancy <6 months for reasons unrelated to heart failure (e.g., metastatic malignancy).
3. Planned transplantation or durable LVAD within 6 months.

**Screening and missingness.** A missing required input prevents interpretation of the complete score. Specify in advance how to analyze missingness, exclusions and potential selection bias. Retain screening counts.

---

# 5. Sample size

An earlier illustration distributed 150 participants equally across three risk bands. No justified sample size or power estimate has been established. Before activation, specify the estimand, anticipated events, precision, site effects, attrition and consequences of any stratified sampling. Do not use the illustration as a recruitment target or assume a mortality gradient.

# 6. Endpoints

## Primary
`out_vital_status` at 12 months. Report unknown status separately. A loss to follow-up does not establish survival.

## Secondary
1. HF hospitalization count: `out_hf_hosp_count`
2. HF ED visit count: `out_hf_ed_count`
3. Days alive and out of hospital: `out_days_alive_oh`
4. Legacy class-count endpoint `out_gdmt_optimized`. A count cannot establish individualized treatment adequacy.
5. KCCQ-12 change from month 1 to month 12 where authorized and both measurements are present. The first monthly record cannot supply a baseline measurement.

## Exploratory
- Match any comparator to the actual population, endpoint, index time and follow-up horizon. GWTG-HF targets in-hospital mortality and cannot serve directly as a 12-month comparator. Check MAGGIC input definitions, target horizon and availability before planning its use.
- The point score supplies no predicted absolute probabilities. A separate probability model would require its own development and evaluation.
- Record actual monitoring routes, failed contacts, changes and barriers separately from resource profiles.

# 7. Assessments & schedule

| Visit | Window | Data captured |
|-|-|-|
| Baseline | Day 0 | `enrollment`, `baseline`, `gdmt_status` |
| Month 1-12 | ±5 days | `monthly_followup` (repeating) |
| 12-month close | Day 365 ±14 | `outcomes_12mo` |

The windows are research examples. Clinical timing and necessary safeguards remain governed by the approved individual care plan. The research template cannot demonstrate delivery, acceptance or contact.

# 8. Statistical analysis plan to develop

Specify the observation unit, time origin, handling of repeated discharges and sites, outcome ascertainment and uncertainty before study activation. Verify that event dates, last known follow-up and missingness are available at the required precision before selecting a time-to-event method. The historical five-form template requires review for these needs.

Choose discrimination measures appropriate to the study endpoint. Compare the original score with a refitted or adjusted model only under distinct, prespecified analyses. Report incomplete inputs, unknown outcomes, sensitivity analyses and exclusions. Assess feasibility indicators separately. Day-90 workflow completion cannot establish predictive performance.

# 9. Governance and reporting

Define clinical and methods oversight, privacy safeguards, consent or applicable determinations, data access, retention and disclosure review. Use the relevant observational reporting guidance and register the final plan as appropriate. Any external sharing requires a separate review and authorization.

# 10. References

- HEARTLAND Protocol v3.3 (Cureus 2026; DOI 10.7759/cureus.104817; historical Zenodo deposit 10.5281/zenodo.19101219).
- Pocock SJ et al. *Predicting survival in heart failure: a risk score based on 39,372 patients from 30 studies* (MAGGIC). Eur Heart J. 2013;34:1404-1413.
- Peterson PN et al. *A validated risk score for in-hospital mortality in patients with heart failure from the American Heart Association Get With The Guidelines-Heart Failure program.* Circ Cardiovasc Qual Outcomes. 2010;3:25-32.
- Mebazaa A et al. *STRONG-HF: Safety, tolerability and efficacy of up-titration of GDMT for acute heart failure.* Lancet. 2022;400:1938-1952.
- Ndumele CE et al. *Cardiovascular-Kidney-Metabolic Health: A Presidential Advisory.* Circulation. 2023;148:1606-1635.
