---
name: test-generator
description: >
  Generate comprehensive unit and integration tests for a TypeScript/React
  codebase produced by the code-generator skill. Scans the repository, identifies
  all testable units, creates test infrastructure (helpers, factories, mocks),
  writes tests category-by-category, runs them, and produces a populated
  Test Report from a template. Use this skill whenever the user wants to generate
  tests, create test cases, add test coverage, write unit tests, write integration
  tests, or run the test generator on a TypeScript/React repository. Trigger on
  phrases like "generate tests", "create test cases", "add test coverage",
  "write tests for this repo", "run test-generator", or any request to produce
  tests for a code-generator output.
---

# Test Generator

Generate comprehensive unit and integration tests for a TypeScript / React / Vitest
codebase, then produce a structured Test Report by populating a template with results.

---

## Inputs

| Input | Required | Description |
|---|---|---|
| Generated repo path | Yes | Path to the TypeScript/React repo (e.g., `<RepoName>-typescript`) |
| Design Document | No | `DD_<RepoName>` file — used to map DD test IDs (UT-xx, IT-xx) to generated tests. If absent, DD mapping section is marked N/A. |

If the repo path is not provided, search for `*-typescript` directories in the main
working directory. If multiple found, ask the user which to target.

---

## Reference Files

Read these before generating any tests:

- **`references/test-catalogue.md`** — Complete catalogue of 9 test categories with
  ~235 test cases. Lists every test ID, target, file location, and individual test cases.
- **`references/test-patterns.md`** — TypeScript/React/Vitest code patterns for each
  category. Includes shared helper templates (renderWithProviders, mockApi, factories).

---

## Output Files

| Output | Location | Description |
|---|---|---|
| Test Report | `<main_dir>/TEST_REPORT_<RepoName>-typescript_<YYYYMMDD>.md` | Populated template with all results |
| Test infrastructure | `<repo>/tests/helpers/` | Shared helpers: renderWithProviders, mockApi, factories |
| Unit tests | `<repo>/tests/unit/` and co-located `*.test.tsx` files | All Category 1–7, 9 tests |
| Integration tests | `<repo>/tests/integration/` | All Category 8 tests |

---

## Step-by-Step Process

### Step 1 — Validate Environment

1. Confirm the repo exists and is a TypeScript/React project:
   ```bash
   ls <repo>/tsconfig.json <repo>/vitest.config.ts <repo>/package.json
   ```
2. Confirm dependencies are installed:
   ```bash
   ls <repo>/node_modules/.package-lock.json
   ```
   If not installed, run `npm install`.
3. Confirm Vitest runs:
   ```bash
   cd <repo> && npx vitest run --reporter=verbose 2>&1 | tail -5
   ```
4. Record pre-existing test counts for the report.

---

### Step 2 — Scan & Classify Testable Units

1. List all source files:
   ```bash
   find <repo>/src -type f -name "*.ts" -o -name "*.tsx" | sort
   ```
2. For each file, identify exported functions, hooks, components, and constants.
3. List all existing test files:
   ```bash
   find <repo>/tests <repo>/src -type f -name "*.test.*" | sort
   ```
4. Produce a gap analysis: which testable units in `references/test-catalogue.md`
   have no corresponding test file. Record this for the report.

---

### Step 3 — Create Test Infrastructure

Read `references/test-patterns.md` and create shared helpers.

Create the following files if they do not exist:

| File | Purpose |
|---|---|
| `tests/helpers/renderWithProviders.tsx` | Full provider wrapper for integration tests |
| `tests/helpers/mockApi.ts` | Typed mock fetch factory and paginated response helper |
| `tests/helpers/factories.ts` | Factory functions for Inventory, Supplier, User, MyCompany |

Verify infrastructure compiles:
```bash
npx tsc --noEmit
```

---

### Step 4 — Generate Tests Category by Category

Work through `references/test-catalogue.md` in order. For each category:

1. **Read** the category's test IDs and expected test cases from the catalogue.
2. **Read** the corresponding code pattern from `references/test-patterns.md`.
3. **Read** the source file being tested to understand its exact API.
4. **Write** the test file at the location specified in the catalogue.
5. **Run** tests after each category to verify:
   ```bash
   npx vitest run <test-file-path>
   ```
6. **Fix** any failures before moving to the next category.
7. **Record** results: test ID, file created, cases count, pass/fail.

**Execution order** (dependencies flow downward):

| Order | Category | Depends On |
|---|---|---|
| 1 | Cat 1 — Pure Functions | Nothing |
| 2 | Cat 9 — API Services | helpers/mockApi.ts |
| 3 | Cat 2 — Shared Hooks | Nothing |
| 4 | Cat 3 — Auth Context | helpers/mockApi.ts |
| 5 | Cat 4 — Shared Components | Nothing |
| 6 | Cat 5 — Feature Forms | Nothing |
| 7 | Cat 6 — Auth Guards | Cat 3 (mocked useAuth) |
| 8 | Cat 7 — Feature Hooks | helpers/factories.ts, helpers/mockApi.ts |
| 9 | Cat 8 — Page Components (Integration) | helpers/renderWithProviders.tsx, helpers/factories.ts |

**Skip rules:**
- If a source file listed in the catalogue does not exist in the repo, skip it and
  record as "Source not found" in the report.
- If a pre-existing test file already covers a test ID adequately, skip it and
  record as "Pre-existing" in the report.
- If a test cannot be made to pass after 2 fix attempts, skip it and record the
  error in the report.

---

### Step 5 — Run Full Suite

1. Run the complete test suite with coverage:
   ```bash
   cd <repo> && npx vitest run --coverage --reporter=verbose 2>&1
   ```
2. If `--coverage` requires an additional package, install it:
   ```bash
   npm install -D @vitest/coverage-v8
   ```
3. Record:
   - Total test files and test cases
   - Passing / Failing / Skipped counts
   - Execution time
   - Per-module coverage percentages (if coverage available)

---

### Step 6 — Map DD Test Specifications (if DD provided)

If a Design Document is available:

1. Read DD Section 8.1 (Unit Tests) — extract all UT-xx IDs and scenarios.
2. Read DD Section 8.2 (Integration Tests) — extract all IT-xx IDs and scenarios.
3. For each DD test ID, find the corresponding generated test and record the mapping.
4. Mark unmapped DD tests as "Not covered" in the report.

If no DD is provided, mark Section 4 of the report as "N/A — no Design Document provided."

---

### Step 7 — Populate Report Template

1. Read `assets/Test_Report_Template.md`.
2. Fill in every `{{placeholder}}` with gathered data:
   - Section 1: Repository metrics from Step 2
   - Section 2: Per-category test tables from Step 4
   - Section 3: Business rule coverage (RULE-xx mapped to test IDs)
   - Section 4: DD test specification mapping from Step 6
   - Section 5: Execution results from Step 5
   - Section 6: Gap analysis (untested units, partial coverage)
   - Section 7: Actionable recommendations
   - Section 8: File tree of all created test files
3. Save the populated report as:
   ```
   TEST_REPORT_<RepoName>-typescript_<YYYYMMDD>.md
   ```
   Place in the **main directory** (one level above the generated repo).

---

### Step 8 — Print Summary to Console

```
====================================================
  TEST GENERATOR — <RepoName>-typescript
====================================================
  Date:           <date>
  Test Framework: Vitest + React Testing Library

  RESULTS
  ──────────────────────────────────────────────
  Source files scanned       <n>
  Testable units identified  <n>
  Pre-existing tests         <n>
  New tests created          <n>
  ──────────────────────────────────────────────
  Total test cases           <n>
  Passing                    <n>
  Failing                    <n>
  Coverage                   <n>%
  ──────────────────────────────────────────────

  Report: <path>
====================================================
```

---

## Quality Rules

1. **Every test must pass** — Do not leave failing tests in the final commit.
   If a test cannot be fixed after 2 attempts, skip it and document the reason.

2. **No test data in source code** — All mock data goes through `tests/helpers/factories.ts`.
   Never hard-code entity objects directly in test files.

3. **Cite DD test IDs** — Where a generated test corresponds to a DD test specification,
   add a comment: `// DD Test: UT-06` or `// DD Test: IT-01`.

4. **One assertion focus per test** — Each `it()` block tests one behaviour. Multiple
   assertions are acceptable only when they verify the same behaviour from different angles.

5. **No test interdependence** — Tests must not depend on execution order. Use
   `beforeEach` for setup, not shared mutable state across tests.

6. **Mock at the boundary** — Mock API modules (`vi.mock('@/features/.../api/...')`),
   not internal functions. Mock `fetch` only in Category 9 (API service tests).

---

## Edge Cases

| Situation | Action |
|---|---|
| Repo has no `vitest.config.ts` | Create one using the pattern from `references/test-patterns.md` |
| Repo has no `@testing-library/react` | Install: `npm install -D @testing-library/react @testing-library/jest-dom @testing-library/user-event jsdom` |
| Source file in catalogue doesn't exist | Skip test ID; record "Source not found" in report |
| Pre-existing test already covers test ID | Skip; record "Pre-existing — <n> cases" in report |
| Test fails and cannot be fixed in 2 attempts | Skip; record error message in report Section 5.3 |
| No DD provided | Mark Sections 3 and 4 of report as "N/A" |
| Coverage tool not available | Report "Coverage not available" in Section 5.2; do not block on this |
| `npm install` fails | Report blocker; stop execution and ask user to resolve |
