# Rehearsing a referral between two sites

**Implementation toolkit v3.5.0-rc.1 · Pending clinical review · Synthetic exercise only**

The [example CSV](../examples/site-coverage-example.csv) is a discussion sheet for two observers. Open it separately from the REDCap research project. It has no patient key and adds no form to template v1.0.2. Do not upload it as a data dictionary, sample record or repeating form. The published toolkit v3.4.1 and instrument archive keep their own versions.

## 1. Compare what the two observers can establish

Choose fictional clinic SIM-A and its 08:00–16:00 UTC shift. Use [worksheet 1](https://heartlandprotocol.org/implementation#resources) independently before reading the example answers. Keep each observer's version. Repeat for another shift or partner when coverage changes.

| State | Evidence for this task and shift |
|---|---|
| L | The local team demonstrated the specified work during rehearsal. |
| P | The partner explicitly accepted that task for this interval. Identify the receiving role, time and reference. |
| G | A required resource is known to be missing. Record the owner, remedy and retest. |
| U | Evidence is incomplete. Treat a blank as unverified. An unanswered request remains open. |

Each CSV row identifies one function and the narrower task actually tested. Review risk assessment, medication review and access, monitoring, discharge education, follow-up, staffing, community support and financial access. Every row needs a reviewer, evidence reference, primary and backup status, and a next check. Keep unresolved roles visible. The person responsible for fixing a gap cannot substitute for a missing qualified reviewer.

Report matching judgments over domains independently rated by both observers. List unknowns out of eight, disagreements and the evidence needed to resolve each one. Keep the original assessments alongside the reconciliation. No tally authorizes patient care.

## 2. Follow the request through an outage

Use [training scenarios S01, S09, S11 and S12](https://app.heartlandprotocol.org/guide#implementation-readiness). Times below are synthetic event labels. They prescribe no response interval.

| Time in UTC | Observed event | What remains open |
|---|---|---|
| 09:00 | A message reaches the regional service. Its reviewer is away. | The sender retains the request and follows the exercise backup plan. |
| 09:15 | The coordinator calls without reaching anyone. | Contact remains unconfirmed. Record the attempt and escalate under the agreed policy. |
| 09:40 | The covering consultant accepts advice on one medication-access issue, reference A2. | P covers advice only. The local team retains access follow-up, communication and the appointment. |
| 10:05 | Advice returns on paper while the electronic record is offline. | Record version, local acknowledgment, owner and next step. Medication acquisition and communication still need evidence. |
| 10:30 | Staff reconcile paper and electronic entries. | Keep the visit U pending evidence. A second absence has no cover, G. Pause the affected work and retest after remediation. |

Repeat the exercise outside the accepted shift. A prior P cannot carry forward without new evidence. A care team would need approved escalation and continuity arrangements before any real workflow.

## 3. Inspect the limits of each field

| Existing dictionary field | Why the exercise needs separate evidence |
|---|---|
| `facility_tier`, `facility_cah`, `county_fips`, `rural_urban` | A single profile or geographic designation cannot convey eight task-specific judgments. An unresolved required tier blocks completion. Never insert a fallback answer. |
| `bl_risk_tier` | The proposed risk band describes a separate patient-level construct. Staffing evidence cannot assign or change it. |
| `mo_track` | A route does not establish availability, consent, a shared choice or successful contact. Do not force a mixed route into an unsupported code. |
| `gdmt_init_tier`, `out_gdmt_optimized` | Legacy strategy and class-count labels are research fields. Do not derive treatment requirements or operational success from them. |
| `bl_enrichd_score`, `gdmt_arni_acei_arb_target` | Hold for clinical review of the conflicting scale bounds and the dose notation for a combination product. Preserve source labels and unresolved units. |

For a later, separately approved feasibility study, set denominators, review windows, safety rules, protected hours by role and backup arrangements in advance. A day-90 decision would consider two consecutive complete periods, staff and participant feedback, and unresolved gaps. Insufficient observations call for adaptation or more observation. An extension up to 12 months total needs explicit agreement. The template's month-12 outcomes form cannot establish the feasibility of a handoff or the predictive validity of the score.
