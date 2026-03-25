# Test Generation Report

**Date:** {{date}}
**Repository:** {{repo_name}}
**Language / Framework:** {{language}}
**Test Framework:** {{test_framework}}
**Design Document:** {{design_doc}}

---

## 1. Repository Analysis

### 1.1 Codebase Summary

| Metric | Count |
|---|---|
| Source files scanned | {{total_source_files}} |
| Testable units identified | {{total_testable_units}} |
| Pre-existing test files | {{pre_existing_test_files}} |
| Pre-existing test cases | {{pre_existing_test_cases}} |
| New test files created | {{new_test_files_created}} |
| New test cases created | {{new_test_cases_created}} |

### 1.2 Test Infrastructure Created

| File | Purpose | Status |
|---|---|---|
{{#infra_files}}
| `{{path}}` | {{purpose}} | {{status}} |
{{/infra_files}}

---

## 2. Test Coverage by Category

### 2.1 Category 1 — Pure Functions (Unit)

**Scope:** Utility functions with no side effects — tested with direct input/output assertions.

| Test ID | Target Function | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat1_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat1_tests}}

**Category subtotal:** {{cat1_total}} test cases

---

### 2.2 Category 2 — Shared Hooks (Unit)

**Scope:** Custom React hooks — tested with `renderHook`, fake timers, and state assertions.

| Test ID | Target Hook | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat2_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat2_tests}}

**Category subtotal:** {{cat2_total}} test cases

---

### 2.3 Category 3 — Auth Context (Unit)

**Scope:** AuthProvider and useAuth hook — tested with mocked authApi and context wrapper.

| Test ID | Target | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat3_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat3_tests}}

**Category subtotal:** {{cat3_total}} test cases

---

### 2.4 Category 4 — Shared Components (Unit)

**Scope:** Reusable UI components — tested with `render`, `screen`, `userEvent`.

| Test ID | Target Component | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat4_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat4_tests}}

**Category subtotal:** {{cat4_total}} test cases

---

### 2.5 Category 5 — Feature Form Components (Unit)

**Scope:** Feature-specific form components — tested with mock callbacks and supplier/role data.

| Test ID | Target Component | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat5_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat5_tests}}

**Category subtotal:** {{cat5_total}} test cases

---

### 2.6 Category 6 — Auth Guards (Unit)

**Scope:** Route guard components — tested with mocked auth context and MemoryRouter.

| Test ID | Target Guard | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat6_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat6_tests}}

**Category subtotal:** {{cat6_total}} test cases

---

### 2.7 Category 7 — Feature Hooks (Unit)

**Scope:** Feature-specific hooks — tested with QueryClient wrapper and mocked API modules.

| Test ID | Target Hook | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat7_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat7_tests}}

**Category subtotal:** {{cat7_total}} test cases

---

### 2.8 Category 8 — Page Components (Integration)

**Scope:** Full page components — tested with all providers, mocked API responses, user interaction flows.

| Test ID | Target Page | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat8_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat8_tests}}

**Category subtotal:** {{cat8_total}} test cases

---

### 2.9 Category 9 — API Services (Unit)

**Scope:** API client and feature API modules — tested with mocked `fetch`.

| Test ID | Target Service | File | Test Cases | Status |
|---|---|---|---|---|
{{#cat9_tests}}
| {{id}} | `{{target}}` | `{{file}}` | {{case_count}} | {{status}} |
{{/cat9_tests}}

**Category subtotal:** {{cat9_total}} test cases

---

## 3. Business Rule Coverage

| Rule ID | Rule Description | Tested By | Status |
|---|---|---|---|
{{#rule_coverage}}
| {{rule_id}} | {{description}} | {{tested_by}} | {{status}} |
{{/rule_coverage}}

---

## 4. Design Document Test Specification Coverage

### 4.1 DD Unit Tests (Section 8.1)

| DD Test ID | Scenario | Mapped to Test | Status |
|---|---|---|---|
{{#dd_unit_tests}}
| {{dd_id}} | {{scenario}} | {{mapped_test}} | {{status}} |
{{/dd_unit_tests}}

### 4.2 DD Integration Tests (Section 8.2)

| DD Test ID | Scenario | Mapped to Test | Status |
|---|---|---|---|
{{#dd_integration_tests}}
| {{dd_id}} | {{scenario}} | {{mapped_test}} | {{status}} |
{{/dd_integration_tests}}

---

## 5. Test Execution Results

### 5.1 Summary

| Metric | Value |
|---|---|
| Total test files | {{total_test_files}} |
| Total test cases | {{total_test_cases}} |
| Passing | {{passing}} |
| Failing | {{failing}} |
| Skipped | {{skipped}} |
| Execution time | {{execution_time}} |

### 5.2 Coverage Report

| Module | Statements | Branches | Functions | Lines |
|---|---|---|---|---|
{{#coverage_modules}}
| `{{module}}` | {{statements}}% | {{branches}}% | {{functions}}% | {{lines}}% |
{{/coverage_modules}}
| **Overall** | **{{overall_statements}}%** | **{{overall_branches}}%** | **{{overall_functions}}%** | **{{overall_lines}}%** |

### 5.3 Failing Tests (if any)

{{#failing_tests}}
| Test | Error | Reason |
|---|---|---|
| `{{test_name}}` | `{{error}}` | {{reason}} |
{{/failing_tests}}
{{^failing_tests}}
All tests passing.
{{/failing_tests}}

---

## 6. Gap Analysis

### 6.1 Untested Units

{{#untested_units}}
- `{{file}}` — {{reason}}
{{/untested_units}}
{{^untested_units}}
No untested units.
{{/untested_units}}

### 6.2 Partial Coverage

{{#partial_coverage}}
- `{{file}}` — {{detail}}
{{/partial_coverage}}
{{^partial_coverage}}
No partial coverage issues.
{{/partial_coverage}}

---

## 7. Recommendations

{{#recommendations}}
- {{.}}
{{/recommendations}}

---

## 8. Files Created

### 8.1 Test Infrastructure

```
{{infra_tree}}
```

### 8.2 Test Files

```
{{test_tree}}
```

---

**Generated by test-generator skill on {{date}}**
