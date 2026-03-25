# Eval Dimension Guide — test-generator-eval

Detailed evidence criteria, auto-cap thresholds, and scoring guidance for each
of the 8 evaluation dimensions. Read this file in full before scoring.

---

## Global Rules

These rules apply across all dimensions:

1. **Count, don't estimate.** Every coverage metric must be expressed as "X of Y"
   with exact numbers. "Most" or "nearly all" is never acceptable.
2. **Cite specifically.** Every rationale must reference at least one concrete
   artefact — file path, test name, line number, pass/fail count, or command output.
3. **Verify before claiming.** Read the actual file before marking a test as Present.
   Confirm the import resolves before claiming a source file is tested.
4. **Bias toward strictness.** When evidence is ambiguous, score lower.
5. **Fabrication > omission.** A phantom reference is worse than a missing test.
   Fabrications trigger penalties and auto-caps; omissions reduce coverage scores.
6. **Auto-caps are hard limits.** If a trigger condition is met, the dimension
   score cannot exceed the cap, even if other evidence supports a higher score.

---

## D1 — Catalogue Coverage (20%)

**What it measures:** Were test IDs from the catalogue attempted?

**Evidence to gather:**
1. Load the test catalogue to get the master list of test IDs per category.
2. For each test ID, check if a corresponding `describe`/`it` block exists.
3. Count: created vs catalogue total per category. Record exact numbers.

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | 95%+ of test IDs implemented |
| 7–8 | 80–94% implemented; missing IDs are non-critical |
| 5–6 | 60–79% implemented; some full categories missing |
| 3–4 | 40–59% implemented; multiple categories absent |
| 1–2 | <40% implemented |

**Auto-caps:**
- 3+ full categories with zero tests → cap at 4
- Any category with 0% coverage that has ≥5 test IDs → cap at 6

**What to cite:** "Cat 4: 7 of 8 test IDs created (U-44 missing)"

---

## D2 — Test Correctness (20%)

**What it measures:** Do generated tests pass? Are assertions testing real behaviour?

**Evidence to gather:**
1. Run `npx vitest run --reporter=verbose` and record pass/fail/skip counts.
2. For each failing test, classify: test bug (wrong assertion/mock) vs source bug.
3. Spot-check 5–10 passing tests:
   - Does the assertion test meaningful behaviour?
   - Flag tautological assertions: `expect(true).toBe(true)`, `expect(x).toBe(x)`
     where x is the same variable used to set up the test.
4. Count tautological assertions (feeds penalty P2).

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | 100% pass rate; all spot-checked assertions are meaningful |
| 7–8 | 95%+ pass rate; 1–2 minor failures; assertions are sound |
| 5–6 | 80–94% pass rate; some assertions are weak |
| 3–4 | 60–79% pass rate; multiple incorrect assertions |
| 1–2 | <60% pass rate or tests don't run at all |

**Auto-caps:**
- >30% of tests failing → cap at 5
- >50% of tests failing → cap at 3 (also triggers G2 gate failure)
- 3+ tautological assertions found in spot-check → cap at 6

**What to cite:** "182 passing, 14 failing (92.9% pass rate). Failing: `auth.test.ts > should redirect` — TypeError on missing mock."

---

## D3 — Source Fidelity (15%)

**What it measures:** Do tests accurately reflect the actual source code's API,
props, return types, and contracts?

**Evidence to gather:**
1. For each category, compare test imports/usage against the actual source file.
2. Check: component props, hook return values, API method signatures, type interfaces.
3. Apply fabrication detection results (Step 5 of SKILL.md):
   - Each phantom reference deducts 1 point from D3.
   - 3+ fabrications → auto-cap at 4.

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | All tests use correct imports, props, signatures matching source; zero fabrications |
| 7–8 | Minor mismatches (optional prop not tested, extra field in mock); zero fabrications |
| 5–6 | Several tests mock/call functions with wrong signatures; 1–2 fabrications |
| 3–4 | Tests generated from catalogue description, not from reading actual source |
| 1–2 | Pervasive mismatches; tests don't reflect the real codebase |

**Auto-caps:**
- 3+ fabrications → cap at 4
- 5+ fabrications → cap at 2
- Any test imports a file that doesn't exist → deduct 1 per instance (before cap check)

**What to cite:** "useInventory.test.ts imports `useInventory` from `src/hooks/useInventory.ts` — verified, file exists, hook returns `{ data, isLoading, error }` matching test destructuring."

---

## D4 — DD Alignment (12%)

**What it measures:** Are DD test specifications (UT-xx, IT-xx) and business rules
(RULE-xx) mapped and covered?

**Evidence to gather:**
1. Read DD Section 8 (or equivalent test spec section) to count UT-xx and IT-xx IDs.
2. Grep for `DD Test:` comments in test files. Count unique DD IDs found.
3. For each mapped test, check if the scenario matches the DD's Given/When/Then spec.
4. For each RULE-xx, verify at least one test exercises it.
5. Record: "X of Y DD test specs mapped" and "X of Y rules covered".

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | 90%+ DD test IDs mapped with matching scenarios; all rules covered |
| 7–8 | 75–89% mapped; rules covered but some UT/IT IDs missing |
| 5–6 | 50–74% mapped; several rules untested |
| 3–4 | <50% mapped; DD test specs largely ignored |
| 1–2 | No DD alignment attempted |

**Auto-caps:**
- DD absent → cap at 5
- Zero `// DD Test:` comments found in any test file → cap at 2
- <25% of DD test specs mapped → cap at 3

**What to cite:** "31 of 38 DD test specs mapped (81.6%). Missing: UT-14 (bulk delete), IT-09 (concurrent edit). All 10 RULE-xx covered."

---

## D5 — Test Quality (12%)

**What it measures:** Are tests readable, isolated, well-named, and following
testing best practices?

**Evidence to gather:**
1. **Naming:** Do `describe` and `it` blocks use clear, behaviour-focused names?
2. **Isolation:** Does each test use `beforeEach` for setup? No shared mutable state?
3. **Single focus:** Does each `it` test one behaviour?
4. **Mock boundary:** Are mocks at the API boundary, not internal functions?
5. **No test interdependence:** Can tests run in any order?
6. **DD Test ID comments:** Are `// DD Test: UT-xx` comments present?

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | Consistent naming, isolated tests, single focus, proper mock boundaries, DD IDs cited |
| 7–8 | Generally good; minor naming issues or occasional multi-assertion tests |
| 5–6 | Readable but some tests are coupled, names are vague, or mocks too broad |
| 3–4 | Hard to understand; tests depend on each other; mocks are incorrect |
| 1–2 | Unreadable; tests are copy-pasted without adaptation |

**Auto-caps:**
- Evidence of shared mutable state across tests (e.g., module-level `let` mutated
  in tests without `beforeEach` reset) → cap at 5
- >50% of `it` blocks have vague names like "should work" or "test 1" → cap at 4

**What to cite:** Good example: `it('should return empty array when no suppliers match filter')`. Bad example: `it('works')`.

---

## D6 — Infrastructure Quality (10%)

**What it measures:** Are shared test helpers correct, typed, and reusable?

**Evidence to gather:**
1. Check render helper (e.g., `renderWithProviders.tsx`) — wraps all required providers?
   Creates fresh state per test?
2. Check factories (e.g., `factories.ts`) — return correctly typed objects matching
   entity interfaces? IDs unique?
3. Check mock utilities (e.g., `mockApi.ts`) — properly mock the API layer? Match
   the real response interface?
4. Verify no helper has hard-coded data that should be parameterised.

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | All helpers typed, reusable, fresh state per test, match source interfaces |
| 7–8 | Helpers work but minor type issues or stale state between tests |
| 5–6 | Helpers present but incomplete — missing providers, or factories missing entities |
| 3–4 | Helpers broken or unused; tests create their own ad-hoc mocks |
| 1–2 | No infrastructure created |

**Auto-caps:**
- No `tests/helpers/` directory or equivalent → cap at 3
- Render helper missing a required provider (e.g., no QueryClient, no Router) → cap at 6
- Factory returns data that doesn't match the source type interface → cap at 5

**What to cite:** "renderWithProviders wraps QueryClientProvider, AuthProvider, ToastProvider, MemoryRouter — all 4 required providers present. Fresh QueryClient created per call."

---

## D7 — Report Completeness (7%)

**What it measures:** Is the Test Report fully populated and accurate?

**Evidence to gather:**
1. Open `TEST_REPORT_*.md` and search for remaining `{{placeholder}}` text.
2. Verify all sections are populated (not empty).
3. Compare reported numbers against actual test run output:
   - If reported pass count differs from actual by >5%, this triggers penalty P5.
4. Verify per-category tables have data for all categories.

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | All sections populated; zero placeholders; numbers match actual run exactly |
| 7–8 | Mostly complete; 1–2 minor sections sparse; numbers within 5% |
| 5–6 | Several sections incomplete or contain placeholder text |
| 3–4 | Report structure present but majority of data missing |
| 1–2 | Report not generated or empty |

**Auto-caps:**
- Any remaining `{{placeholder}}` text → cap at 7
- 3+ remaining placeholders → cap at 4
- Reported pass count differs from actual by >10% → cap at 5
- Report not found → score 1 (not a cap — hard score)

**What to cite:** "All 8 sections populated. Zero placeholders. Report claims 196 passing; actual run shows 192 (2.1% deviation — within threshold)."

---

## D8 — Execution Reliability (4%)

**What it measures:** Can the full suite run from clean install with zero manual steps?

**Evidence to gather:**
1. Run from repo root:
   ```bash
   npm install && npx vitest run
   ```
2. Check for: missing dependencies, import errors, config issues, env var requirements.
3. Verify test config includes all test file paths.
4. Verify setup file (e.g., `tests/setup.ts`) is properly configured.

**Scoring guidance:**

| Score | Criteria |
|---|---|
| 9–10 | `npm install && npx vitest run` succeeds with zero manual steps |
| 7–8 | Runs with one minor fix (e.g., missing dev dependency easily added) |
| 5–6 | Requires 2–3 manual fixes to run |
| 3–4 | Significant configuration issues; many imports broken |
| 1–2 | Cannot run tests at all |

**Auto-caps:**
- `npm install` fails → cap at 2
- `npx vitest run` crashes (not test failures — process crash) → cap at 2
- 5+ import/module-not-found errors → cap at 4

**What to cite:** "`npm install` completed in 12s. `npx vitest run` executed 196 tests across 24 files in 8.4s. Zero configuration errors."

---

## Evidence Collection Checklist

Complete this checklist during Step 6. Every box must be checked before scoring.

```
EXECUTION
[ ] Run npx vitest run --reporter=verbose — record pass/fail/skip counts
[ ] Record execution time and any errors
[ ] Confirm npm install succeeds cleanly

COVERAGE COUNTS
[ ] Count test files: find tests/ src/ -name "*.test.*" | wc -l
[ ] Count test IDs per category vs catalogue (exact X of Y)
[ ] List all missing test IDs by category

FABRICATION CHECK
[ ] Sample 10–15 test files
[ ] Verify each import resolves to a real source file
[ ] Verify imported functions/components exist in those files
[ ] Count phantom references

DD ALIGNMENT
[ ] Count total DD UT-xx and IT-xx from DD Section 8
[ ] Grep for "DD Test:" comments: grep -r "DD Test:" tests/ | wc -l
[ ] Map each DD spec to a generated test
[ ] Check RULE-xx coverage

QUALITY SPOT-CHECKS
[ ] Spot-check 5–10 assertions for meaningfulness
[ ] Check 3 test files for naming conventions
[ ] Check 3 test files for isolation (beforeEach, no shared state)
[ ] Verify mock boundaries (API-level, not internal)

INFRASTRUCTURE
[ ] Check render helper — all providers present?
[ ] Check factories — types match source interfaces?
[ ] Check mock utilities — proper Response mocking?
[ ] Fresh state per test (no shared QueryClient)?

REPORT
[ ] Search for {{placeholder}} text in TEST_REPORT_*.md
[ ] Compare reported numbers vs actual run
[ ] All sections populated?

PENALTIES
[ ] Count phantom tests (P1)
[ ] Count tautological assertions (P2)
[ ] Grep for hardcoded secrets (P3)
[ ] Count unjustified skips (P4)
[ ] Check report data mismatch (P5)
```

---

## Scoring Bands (Quick Reference)

| Score | Band | Meaning |
|-------|------|---------|
| 9–10 | Exceptional | Near-perfect execution |
| 7–8 | Strong | Minor gaps only |
| 5–6 | Adequate | Significant gaps but core paths covered |
| 3–4 | Weak | Many failures or missing categories |
| 1–2 | Failing | Fundamentally broken |

---

## Auto-Cap Summary (All Dimensions)

| Trigger | Dimension | Cap |
|---------|-----------|-----|
| 3+ full categories with zero tests | D1 | 4 |
| Category with 0% and ≥5 IDs | D1 | 6 |
| >30% tests failing | D2 | 5 |
| >50% tests failing | D2 | 3 |
| 3+ tautological assertions | D2 | 6 |
| 3+ fabrications | D3 | 4 |
| 5+ fabrications | D3 | 2 |
| DD absent | D4 | 5 |
| Zero DD Test comments | D4 | 2 |
| <25% DD specs mapped | D4 | 3 |
| Shared mutable state across tests | D5 | 5 |
| >50% vague test names | D5 | 4 |
| No helpers directory | D6 | 3 |
| Render helper missing provider | D6 | 6 |
| Factory type mismatch | D6 | 5 |
| Any remaining placeholder | D7 | 7 |
| 3+ remaining placeholders | D7 | 4 |
| Report numbers >10% off | D7 | 5 |
| npm install fails | D8 | 2 |
| vitest crashes | D8 | 2 |
| 5+ import errors | D8 | 4 |
| **Any critical gate fails** | **Composite** | **4.0** |
