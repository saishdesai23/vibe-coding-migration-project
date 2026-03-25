# Document Evaluation Report
**Task:** {{TASK_NAME}}
**Definition:** {{TASK_DEFINITION}}
**Date:** {{EVAL_DATE}}

---

## Inputs

| Input | File | Present |
|-------|------|---------|
| Markdown document | {{MARKDOWN_FILE}} | {{MARKDOWN_PRESENT}} |
| Code repository | {{CODE_REPO}} | {{CODE_REPO_PRESENT}} |
| Output under evaluation | {{OUTPUT_FILE}}.md | ✅ Required |

---

## Dimension Scores

| Dimension | Score | Weight | Weighted | Rationale |
|-----------|:-----:|:------:|:--------:|-----------|
| D1 Input Coverage | {{D1_SCORE}} | 20% | {{D1_WEIGHTED}} | {{D1_RATIONALE}} |
| D2 Translation Accuracy | {{D2_SCORE}} | 20% | {{D2_WEIGHTED}} | {{D2_RATIONALE}} |
| D3 Template Adherence | {{D3_SCORE}} | 15% | {{D3_WEIGHTED}} | {{D3_RATIONALE}} |
| D4 Source Traceability | {{D4_SCORE}} | 12% | {{D4_WEIGHTED}} | {{D4_RATIONALE}} |
| D5 Synthesis Quality | {{D5_SCORE}} | 12% | {{D5_WEIGHTED}} | {{D5_RATIONALE}} |
| D6 Clarity & Readability | {{D6_SCORE}} | 10% | {{D6_WEIGHTED}} | {{D6_RATIONALE}} |
| D7 Insight & Value Add | {{D7_SCORE}} | 7% | {{D7_WEIGHTED}} | {{D7_RATIONALE}} |
| D8 Actionability | {{D8_SCORE}} | 4% | {{D8_WEIGHTED}} | {{D8_RATIONALE}} |
| **Composite** | | **100%** | **{{COMPOSITE_SCORE}}** | |

---

## Critical Dimension Gate

| Check | Result |
|-------|--------|
| D1 ≥ 5 | {{D1_GATE}} |
| D2 ≥ 5 | {{D2_GATE}} |
| D3 ≥ 5 | {{D3_GATE}} |
| **Gate Status** | **{{GATE_STATUS}}** |

{{GATE_NOTE}}

---

## Composite Score

**{{COMPOSITE_SCORE}} / 10 — {{SCORING_BAND}}**

```
({{D1_SCORE}} × 0.20) + ({{D2_SCORE}} × 0.20) + ({{D3_SCORE}} × 0.15) + ({{D4_SCORE}} × 0.12)
+ ({{D5_SCORE}} × 0.12) + ({{D6_SCORE}} × 0.10) + ({{D7_SCORE}} × 0.07) + ({{D8_SCORE}} × 0.04)
= {{COMPOSITE_SCORE}}
```

| Band | Range |
|------|-------|
| Exceptional | 9–10 |
| Strong | 7–8 |
| Adequate | 5–6 |
| Weak | 3–4 |
| Failing | 1–2 |

---

## Strengths

{{STRENGTHS}}

---

## Improvement Areas

{{IMPROVEMENT_AREAS}}

---

## Conclusion

> **Score:** {{COMPOSITE_SCORE}} / 10 | **Band:** {{SCORING_BAND}} | **Gate:** {{GATE_STATUS}}
>
> **Assessment:** {{CONCLUSION_ASSESSMENT}}
>
> **Top Issue:** {{CONCLUSION_TOP_ISSUE}}
>
> **Recommendation:** {{CONCLUSION_RECOMMENDATION}}

---

## Placeholder Reference

> **Remove this section before saving the final report.**

| Placeholder | Type | Description |
|-------------|------|-------------|
| `{{TASK_NAME}}` | string | Human-readable name of the task being evaluated |
| `{{TASK_DEFINITION}}` | string | Concise description of what the task produces and who the intended audience is |
| `{{EVAL_DATE}}` | string | Date of evaluation in YYYY-MM-DD format |
| `{{MARKDOWN_FILE}}` | string | Filename of the upstream markdown document, or `not provided` |
| `{{MARKDOWN_PRESENT}}` | string | `✅ Yes` or `not provided` |
| `{{CODE_REPO}}` | string | Name of the code repository, or `not provided` |
| `{{CODE_REPO_PRESENT}}` | string | `✅ Yes` or `not provided` |
| `{{OUTPUT_FILE}}` | string | Filename of the populated document under evaluation |
| `{{D1_SCORE}}` – `{{D8_SCORE}}` | integer | Score for each dimension, 1–10 whole integers only |
| `{{D1_WEIGHTED}}` – `{{D8_WEIGHTED}}` | number | Score × weight (e.g. 8 × 0.20 = 1.60) |
| `{{COMPOSITE_SCORE}}` | number | Sum of all weighted scores, expressed as X.XX / 10 |
| `{{D1_RATIONALE}}` – `{{D8_RATIONALE}}` | string | 1–2 sentences citing specific evidence |
| `{{D1_GATE}}` – `{{D3_GATE}}` | string | `✅ PASS` or `❌ FAIL (score: N)` |
| `{{GATE_STATUS}}` | string | `PASS` or `FAIL` |
| `{{GATE_NOTE}}` | string | If FAIL: "Gate failed on D{N}. Composite capped at 4.0." If PASS: leave empty |
| `{{SCORING_BAND}}` | string | One of: Exceptional, Strong, Adequate, Weak, Failing |
| `{{STRENGTHS}}` | list | Bulleted strengths grouped as **Exceptional / Notable / Solid** if > 6 items |
| `{{IMPROVEMENT_AREAS}}` | list | Bulleted gaps grouped as **Critical / Moderate / Minor** if > 6 items |
| `{{CONCLUSION_ASSESSMENT}}` | string | One sentence: what the REDD got right overall |
| `{{CONCLUSION_TOP_ISSUE}}` | string | One sentence: the single most important issue to fix |
| `{{CONCLUSION_RECOMMENDATION}}` | string | One of: `Ready for use`, `Ready after minor fixes`, `Requires rework on [dimensions]`, `Requires full regeneration` |

---

## Appendix — Dimension Definitions

### D1 — Input Coverage (20%) — Critical

Did the AI extract all relevant information from every input provided? For a code repository, all modules, entities, screens, operations, and rules must be represented. Coverage is measured as `(items in output) / (items in ground truth) × 100%` per category. Nothing important should be omitted or overlooked. Auto-fails the gate if below 5.

**10** = 100% coverage across all categories. **1** = below 20% coverage.

---

### D2 — Translation Accuracy (20%) — Critical

Are the facts, entities, relationships, and logic in the output a correct and faithful representation of the source code? Minimum 10 spot-checks required, distributed across layers. Errors of interpretation, misnamed entities, wrong values, inverted logic, or fabricated claims all reduce this score. Error rate = `(incorrect checks) / (total checks) × 100%`. Auto-fails the gate if below 5.

**10** = 0% error rate across all spot-checks. **1** = majority of claims contradict the source.

---

### D3 — Template Adherence (15%) — Critical

Is every section and field of the output template correctly and fully populated? No placeholder text should remain, no required sections should be skipped, all block formats must be correct, and the structure must not deviate from the template. Auto-fails the gate if below 5.

**10** = every section populated, zero unfilled placeholders, all formats correct. **1** = template structure broken.

---

### D4 — Source Traceability (12%)

Can every claim, value, or decision in the output be traced to a specific file in the code repository? RULE blocks must cite `Source:`, SCREEN blocks must cite `Source Module:`, OPERATION blocks must cite `Invoked from:`. Cross-layer references must use `(→ Lx.Identifier)` notation consistently. Gaps must be explicitly flagged, not silently omitted.

**10** = 100% traceability with all cross-references present and correct. **1** = no traceability evident.

---

### D5 — Synthesis Quality (12%)

Are the seven layers internally coherent and correctly cross-connected? L3→L4, L4→L5, L5→L2, L5→L6, and L3→L7 connections must be present and correct. Conflicts between layers must be surfaced explicitly rather than silently resolved. Wrong cross-references (pointing to non-existent identifiers) are penalised.

**10** = all cross-layer references correct, no conflicts, layers tell a consistent story. **1** = layers contradict each other.

---

### D6 — Clarity & Readability (10%)

Can the intended audience use this document without consulting the source code? Pseudocode must be free of source-language keywords, ORM calls, and framework syntax. Types outside Section 2.4 must use canonical vocabulary. Descriptions must be in plain English. No contradictions between sections.

**10** = zero source-language syntax, zero raw types, plain English throughout. **1** = incomprehensible without the original codebase.

---

### D7 — Insight & Value Add (7%)

Does the output surface non-obvious patterns, risks, or relationships that go beyond mechanical extraction? Security risks must name specific files/methods. Portability flags must be actionable. Edge cases must derive from actual code boundaries. Measured as specificity ratio = `(specific entries) / (total entries) × 100%`.

**10** = 90%+ specificity, insightful findings throughout. **1** = boilerplate only, no insight.

---

### D8 — Actionability (4%)

Can a developer immediately build from this document without asking a single question? Layer 2 entities, Layer 5 operations, and Layer 7 tests must each be self-contained and implementable from the document alone. Ambiguous sections that require clarification are penalised.

**10** = zero clarifications needed, fully self-contained. **1** = not usable as an implementation contract.
