# DD Evaluation Report — {{OUTPUT_FILE}}

**Date:** {{DATE}}
**Evaluator:** dd-generator-eval skill
**Band:** {{BAND}}
**Gate Status:** {{GATE_STATUS}}

---

## Inputs Evaluated

| # | Input | File | Present |
|---|---|---|---|
| 1 | Design Document (under evaluation) | {{OUTPUT_FILE}}.md | Yes |
| 2 | Arch Standard Document | {{ASD_FILE}} | {{ASD_PRESENT}} |
| 3 | Reverse-Engineered Design Document | {{REDD_FILE}} | {{REDD_PRESENT}} |
| 4 | Technical Debt Document | {{TDD_FILE}} | {{TDD_PRESENT}} |
| 5 | Source repository | {{CODE_REPO}} | {{CODE_REPO_PRESENT}} |
| 6 | Design Document Template | {{DD_TEMPLATE_FILE}} | {{DD_TEMPLATE_PRESENT}} |

---

## Coverage Baseline

Counts extracted from inputs before scoring. Gaps drive D1 and D3 scores.

| Item | Expected | Found in DD | Gap |
|---|---|---|---|
| REDD-L2 Entities | {{REDD_ENTITY_COUNT}} | {{DD_ENTITY_COUNT}} | {{ENTITY_GAP}} |
| REDD-L3 Business Rules | {{REDD_RULE_COUNT}} | {{DD_RULE_COUNT}} | {{RULE_GAP}} |
| REDD-L4 Screens | {{REDD_SCREEN_COUNT}} | {{DD_SCREEN_COUNT}} | {{SCREEN_GAP}} |
| REDD-L5 Operations | {{REDD_OP_COUNT}} | {{DD_OP_COUNT}} | {{OP_GAP}} |
| REDD-L6 Roles | {{REDD_ROLE_COUNT}} | {{DD_ROLE_COUNT}} | {{ROLE_GAP}} |
| TDD Critical Items | {{TDD_CRITICAL_COUNT}} | {{DD_CRITICAL_MITIGATED}} | {{CRITICAL_GAP}} |
| TDD High Items | {{TDD_HIGH_COUNT}} | {{DD_HIGH_MITIGATED}} | {{HIGH_GAP}} |
| ASD Tech Stack Rows | {{ASD_TECH_COUNT}} | {{DD_TECH_COUNT}} | {{TECH_GAP}} |
| Template Sections (##/###) | {{TEMPLATE_SECTION_COUNT}} | {{DD_SECTION_COUNT}} | {{SECTION_GAP}} |
| Unresolved Placeholders | 0 | {{DD_UNRESOLVED_PLACEHOLDER_COUNT}} | {{PLACEHOLDER_GAP}} |

---

## Fabrication Check

| Check | Result |
|---|---|
| Entity/rule/op references verified | {{FABRICATION_ENTITY_RESULT}} |
| Technology choices verified against ASD | {{FABRICATION_TECH_RESULT}} |
| TDD mitigation IDs verified | {{FABRICATION_TDD_RESULT}} |
| **Total fabrications found** | **{{FABRICATION_COUNT}}** |
| **D2 penalty applied** | {{FABRICATION_PENALTY}} |

---

## Dimension Scores

| Dimension | Score (/10) | Weight | Weighted | Rationale |
|-----------|-------------|--------|----------|-----------|
| D1 Input Coverage | {{D1_SCORE}} | 20% | {{D1_WEIGHTED}} | {{D1_RATIONALE}} |
| D2 Translation Accuracy | {{D2_SCORE}} | 20% | {{D2_WEIGHTED}} | {{D2_RATIONALE}} |
| D3 Template Adherence | {{D3_SCORE}} | 15% | {{D3_WEIGHTED}} | {{D3_RATIONALE}} |
| D4 Source Traceability | {{D4_SCORE}} | 10% | {{D4_WEIGHTED}} | {{D4_RATIONALE}} |
| D5 Synthesis Quality | {{D5_SCORE}} | 12% | {{D5_WEIGHTED}} | {{D5_RATIONALE}} |
| D6 Clarity & Readability | {{D6_SCORE}} | 8% | {{D6_WEIGHTED}} | {{D6_RATIONALE}} |
| D7 Actionability | {{D7_SCORE}} | 10% | {{D7_WEIGHTED}} | {{D7_RATIONALE}} |
| D8 Insight & Value Add | {{D8_SCORE}} | 5% | {{D8_WEIGHTED}} | {{D8_RATIONALE}} |
| **Composite** | | **100%** | **{{COMPOSITE_SCORE}}** | |

**Composite Calculation:**
```
({{D1_SCORE}} x 0.20) + ({{D2_SCORE}} x 0.20) + ({{D3_SCORE}} x 0.15) + ({{D4_SCORE}} x 0.10)
+ ({{D5_SCORE}} x 0.12) + ({{D6_SCORE}} x 0.08) + ({{D7_SCORE}} x 0.10) + ({{D8_SCORE}} x 0.05)
= {{COMPOSITE_SCORE}} / 10
```

{{GATE_NOTE}}

---

## Strengths

{{STRENGTHS}}

---

## Improvement Areas

> **Critical** = blocks code generation or contains factual errors; must fix.
> **Moderate** = reduces quality; should fix.
> **Minor** = polish; fix if time permits.

{{IMPROVEMENT_AREAS}}

---

## Conclusion

**{{COMPOSITE_SCORE}} / 10 — {{BAND}}**

{{CONCLUSION}}

---

## Placeholder Reference

> Remove this section before delivering the final report.

| Placeholder | Description |
|-------------|-------------|
| `{{OUTPUT_FILE}}` | DD filename without extension, e.g. `DD_MyApp` |
| `{{DATE}}` | Evaluation date in YYYY-MM-DD format |
| `{{BAND}}` | Scoring band: Exceptional / Strong / Adequate / Weak / Failing |
| `{{GATE_STATUS}}` | `PASS` or `FAIL (D1/D2/D3 < 5)` |
| `{{ASD_FILE}}` | ASD filename or `not provided` |
| `{{ASD_PRESENT}}` | `Yes` or `No` |
| `{{REDD_FILE}}` | REDD filename or `not provided` |
| `{{REDD_PRESENT}}` | `Yes` or `No` |
| `{{TDD_FILE}}` | TDD filename or `not provided` |
| `{{TDD_PRESENT}}` | `Yes` or `No` |
| `{{CODE_REPO}}` | Source repo name/path or `not provided` |
| `{{CODE_REPO_PRESENT}}` | `Yes` or `No` |
| `{{DD_TEMPLATE_FILE}}` | Template filename or `not provided` |
| `{{DD_TEMPLATE_PRESENT}}` | `Yes` or `No` |
| `{{REDD_*_COUNT}}` / `{{DD_*_COUNT}}` | Integer counts from baseline |
| `{{*_GAP}}` | `None` or list of missing items |
| `{{FABRICATION_*}}` | Fabrication check results |
| `{{D1_SCORE}}` – `{{D8_SCORE}}` | Whole integer 1–10 |
| `{{D1_WEIGHTED}}` – `{{D8_WEIGHTED}}` | Score x weight, e.g. `8 x 0.20 = 1.60` |
| `{{D1_RATIONALE}}` – `{{D8_RATIONALE}}` | 1–2 sentences with specific evidence |
| `{{COMPOSITE_SCORE}}` | Sum of weighted scores, X.XX / 10 |
| `{{GATE_NOTE}}` | Empty if PASS, or "Gate triggered: composite capped at 4.0 due to Dx < 5" |
| `{{STRENGTHS}}` | Bulleted list grouped Exceptional / Notable / Solid |
| `{{IMPROVEMENT_AREAS}}` | Bulleted list grouped Critical / Moderate / Minor |
| `{{CONCLUSION}}` | 1–2 sentence verdict on fitness for code generation |
