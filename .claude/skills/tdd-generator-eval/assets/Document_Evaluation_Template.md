# TDD Evaluation Report

**Document:** {{OUTPUT_FILE}}.md
**Repository:** {{CODE_REPO}}
**Date:** {{EVAL_DATE}}

---

## Scorecard

| # | Dimension | Wt | Score | Weighted | Key Evidence |
|---|-----------|---:|------:|---------:|--------------|
| D1 | Input Coverage | 20% | {{D1_SCORE}} | {{D1_WEIGHTED}} | {{D1_EVIDENCE}} |
| D2 | Translation Accuracy | 20% | {{D2_SCORE}} | {{D2_WEIGHTED}} | {{D2_EVIDENCE}} |
| D3 | Template Adherence | 15% | {{D3_SCORE}} | {{D3_WEIGHTED}} | {{D3_EVIDENCE}} |
| D4 | Source Traceability | 12% | {{D4_SCORE}} | {{D4_WEIGHTED}} | {{D4_EVIDENCE}} |
| D5 | Synthesis Quality | 12% | {{D5_SCORE}} | {{D5_WEIGHTED}} | {{D5_EVIDENCE}} |
| D6 | Clarity & Readability | 10% | {{D6_SCORE}} | {{D6_WEIGHTED}} | {{D6_EVIDENCE}} |
| D7 | Insight & Value Add | 7% | {{D7_SCORE}} | {{D7_WEIGHTED}} | {{D7_EVIDENCE}} |
| D8 | Actionability | 4% | {{D8_SCORE}} | {{D8_WEIGHTED}} | {{D8_EVIDENCE}} |
| | **Composite** | **100%** | | **{{COMPOSITE_SCORE}}** | |

---

## Result

**Composite Score: {{COMPOSITE_SCORE}} / 10** — **{{RESULT_BAND}}**

{{GATE_STATUS}}

| Band | Range | Meaning |
|------|------:|---------|
| PASS | 7.50–10.0 | Fit for downstream use without rework |
| BORDERLINE | 5.00–7.49 | Usable with targeted fixes listed below |
| FAIL | 0.00–4.99 | Requires regeneration or major rework |

---

## Hard-Fail Gates

These gates cap the composite score regardless of other dimensions.

| Gate | Rule | Status |
|------|------|--------|
| G1 — Accuracy floor | D2 < 5.0 → composite capped at 4.99 (auto-FAIL) | {{G1_STATUS}} |
| G2 — Template floor | D3 < 5.0 → composite capped at 4.99 (auto-FAIL) | {{G2_STATUS}} |
| G3 — Fabrication | Any spot-check `incorrect` on high-confidence claim → D2 capped at 5.5 | {{G3_STATUS}} |
| G4 — Traceability floor | D4 < 4.0 → composite capped at 5.50 | {{G4_STATUS}} |
| G5 — Synthesis floor | D5 < 4.0 → composite capped at 5.50 | {{G5_STATUS}} |

---

## Top Strengths (max 3)

{{STRENGTHS}}

---

## Issues (ranked by severity)

| # | Severity | Dimension | Issue | Fix |
|---|----------|-----------|-------|-----|
{{ISSUES_TABLE}}

> Severity: **CRITICAL** = missing/fabricated content; **MAJOR** = weak evidence or broken formula; **MINOR** = clarity or formatting gap.

---

## Conclusion

{{CONCLUSION}}

---

## Placeholder Reference

> Remove this section before delivering the final report.

| Placeholder | Type | Description |
|-------------|------|-------------|
| `{{OUTPUT_FILE}}` | string | TDD filename under evaluation (without `.md`) |
| `{{CODE_REPO}}` | string | Name of the repository directory |
| `{{EVAL_DATE}}` | string | Evaluation date in YYYY-MM-DD format |
| `{{D1_SCORE}}`–`{{D8_SCORE}}` | number | Score for each dimension, 1–10 in 0.5 increments |
| `{{D1_WEIGHTED}}`–`{{D8_WEIGHTED}}` | number | Score × weight, 2 decimal places |
| `{{D1_EVIDENCE}}`–`{{D8_EVIDENCE}}` | string | One sentence citing specific script output or TDD content |
| `{{COMPOSITE_SCORE}}` | number | Sum of all weighted scores, 2 decimal places |
| `{{RESULT_BAND}}` | string | `PASS`, `BORDERLINE`, or `FAIL` |
| `{{GATE_STATUS}}` | string | If any gate triggered: "**Gate G[N] triggered:** [explanation]". If none: "No hard-fail gates triggered." |
| `{{G1_STATUS}}`–`{{G5_STATUS}}` | string | `PASS` or `TRIGGERED — [detail]` |
| `{{STRENGTHS}}` | list | Exactly 3 bullet points, each one sentence |
| `{{ISSUES_TABLE}}` | table rows | Up to 5 rows in `| # | Severity | Dimension | Issue | Fix |` format, ranked CRITICAL → MAJOR → MINOR |
| `{{CONCLUSION}}` | string | 2–3 sentences: (1) what the TDD got right, (2) what must be fixed, (3) whether it is fit for use by the DD generator |
