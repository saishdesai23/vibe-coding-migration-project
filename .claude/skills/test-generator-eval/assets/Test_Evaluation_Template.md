# Test Generator Evaluation Report

**Repo:** {{REPO_NAME}}
**Date:** {{DATE}}
**Design Document:** {{DD_FILE}}
**Test Report:** {{TEST_REPORT_FILE}}

---

## 1. Critical Gates

Gates are binary. **Any FAIL caps the composite at 4.0 and forces a FAIL verdict.**

| Gate | Criterion | Result | Measured Value |
|------|-----------|--------|----------------|
| G1 | Tests execute without crash | {{G1_RESULT}} | {{G1_DETAIL}} |
| G2 | Pass rate ≥ 50% | {{G2_RESULT}} | {{G2_DETAIL}} |
| G3 | DD test spec coverage ≥ 40% | {{G3_RESULT}} | {{G3_DETAIL}} |

**Gate Status:** {{GATE_STATUS}}

---

## 2. Execution Summary

| Metric | Value |
|--------|-------|
| Test files | {{TEST_FILE_COUNT}} |
| Test cases (total) | {{TOTAL_TESTS}} |
| Passing | {{PASSING_TESTS}} |
| Failing | {{FAILING_TESTS}} |
| Skipped | {{SKIPPED_TESTS}} |
| Pass rate | {{PASS_RATE}}% |
| Execution time | {{EXEC_TIME}} |

---

## 3. Dimension Scores

| # | Dimension | Score | Weight | Weighted | Rationale |
|---|-----------|-------|--------|----------|-----------|
| D1 | Catalogue Coverage | {{D1_SCORE}} | 20% | {{D1_WEIGHTED}} | {{D1_RATIONALE}} |
| D2 | Test Correctness | {{D2_SCORE}} | 20% | {{D2_WEIGHTED}} | {{D2_RATIONALE}} |
| D3 | Source Fidelity | {{D3_SCORE}} | 15% | {{D3_WEIGHTED}} | {{D3_RATIONALE}} |
| D4 | DD Alignment | {{D4_SCORE}} | 12% | {{D4_WEIGHTED}} | {{D4_RATIONALE}} |
| D5 | Test Quality | {{D5_SCORE}} | 12% | {{D5_WEIGHTED}} | {{D5_RATIONALE}} |
| D6 | Infrastructure Quality | {{D6_SCORE}} | 10% | {{D6_WEIGHTED}} | {{D6_RATIONALE}} |
| D7 | Report Completeness | {{D7_SCORE}} | 7% | {{D7_WEIGHTED}} | {{D7_RATIONALE}} |
| D8 | Execution Reliability | {{D8_SCORE}} | 4% | {{D8_WEIGHTED}} | {{D8_RATIONALE}} |

**Raw Composite:** {{RAW_COMPOSITE}} / 10

---

## 4. Penalty Matrix

| ID | Trigger | Count | Deduction |
|----|---------|-------|-----------|
| P1 | Phantom tests (non-existent source imports) | {{P1_COUNT}} | {{P1_DEDUCTION}} |
| P2 | Tautological assertions | {{P2_COUNT}} | {{P2_DEDUCTION}} |
| P3 | Hardcoded secrets in test files | {{P3_COUNT}} | {{P3_DEDUCTION}} |
| P4 | Unjustified `it.skip` / `it.todo` | {{P4_COUNT}} | {{P4_DEDUCTION}} |
| P5 | Report data mismatch (>5% deviation) | {{P5_COUNT}} | {{P5_DEDUCTION}} |
| | **Total Penalties** | | **{{PENALTY_TOTAL}}** |

---

## 5. Fabrication Detection

**Samples checked:** {{FABRICATION_SAMPLE_COUNT}}
**Fabrications found:** {{FABRICATION_COUNT}}

{{#fabrications}}
| Test File | Phantom Reference | What's Wrong |
|-----------|-------------------|--------------|
| {{file}} | {{reference}} | {{issue}} |
{{/fabrications}}
{{^fabrications}}
No fabrications detected.
{{/fabrications}}

---

## 6. Final Score

```
Raw Composite:    {{RAW_COMPOSITE}}
Penalties:       −{{PENALTY_TOTAL}}
Gate Cap:         {{GATE_CAP_APPLIED}}
──────────────────────────
FINAL SCORE:      {{FINAL_SCORE}} / 10
```

---

## 7. Catalogue Coverage Detail

| Category | Catalogue IDs | Created | Passing | Missing IDs | Coverage |
|----------|---------------|---------|---------|-------------|----------|
{{#category_coverage}}
| {{category}} | {{catalogue_count}} | {{created_count}} | {{passing_count}} | {{missing_ids}} | {{coverage_pct}}% |
{{/category_coverage}}
| **Total** | **{{total_catalogue}}** | **{{total_created}}** | **{{total_passing}}** | | **{{total_coverage_pct}}%** |

---

## 8. DD Alignment Summary

**DD test specs mapped:** {{DD_MAPPED}} of {{DD_TOTAL}} ({{DD_MAPPED_PCT}}%)
**RULE-xx covered:** {{RULES_COVERED}} of {{RULES_TOTAL}}

### Unmapped DD Specs (sample)

{{#unmapped_dd_specs}}
- **{{dd_id}}** — {{scenario}} — Not found in generated tests
{{/unmapped_dd_specs}}
{{^unmapped_dd_specs}}
All DD test specs mapped.
{{/unmapped_dd_specs}}

---

## 9. Failing Tests (if any)

{{#failing_tests}}
| Test File | Test Name | Error Summary | Root Cause |
|-----------|-----------|---------------|------------|
| {{file}} | {{name}} | {{error}} | {{cause}} |
{{/failing_tests}}
{{^failing_tests}}
All tests passing.
{{/failing_tests}}

---

## 10. Strengths & Issues

### Strengths
{{STRENGTHS}}

### Issues
> Grouped as **Critical** (blocks PASS) / **Moderate** / **Minor**

{{ISSUES}}

---

## 11. Verdict

| | |
|---|---|
| **Final Score** | **{{FINAL_SCORE}} / 10** |
| **Verdict** | **{{VERDICT}}** |
| **Conclusion** | {{CONCLUSION}} |

**Verdict thresholds:** PASS ≥ 7.0 | CONDITIONAL PASS ≥ 5.0 | FAIL < 5.0 or any gate failure
