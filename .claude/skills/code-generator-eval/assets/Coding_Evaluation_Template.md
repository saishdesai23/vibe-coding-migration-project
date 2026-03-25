# Coding Evaluation Framework
**Task:** {{TASK_NAME}}
**Task Definition:** {{TASK_DEFINITION}}

---

## Purpose

This is an evaluation template. It is populated by an agent or skill at runtime using the inputs it has already processed. It defines the structure, dimensions, scoring logic, critical gates, and penalty rules for evaluating any code output against a design document — regardless of programming language or framework.

---

## Inputs

The following values are supplied by the agent or skill at the time of evaluation. The template does not define how they are sourced.

| # | Input | Description |
|---|---|---|
| 1 | **Design Documentation** | The specification the code should implement — components, data models, architecture, behaviour, and interactions |
| 2 | **Code Output** | The actual code produced in response to the design documentation |

---

## Output

The agent or skill produces the completed evaluation report by populating all sections of this template. The output is a Markdown file.

---

## Critical Gates (Pre-Scoring)

Before scoring dimensions, evaluate these binary gates. If **any** gate fails, the overall score is **capped at 40/100** and the verdict is automatically **FAIL**, regardless of dimension scores.

| Gate | Condition | How to verify |
|---|---|---|
| G1 — Builds | The repo compiles or starts without errors using its manifest (`npm install && npm run build`, `pip install -e .`, `go build ./...`, etc.) | Run the build command; record stdout/stderr |
| G2 — Entry Point | A runnable entry point exists (`main.*`, `app.*`, `index.*`, `program.*`) | Glob for entry point files; confirm one is referenced by manifest scripts |
| G3 — Majority Coverage | Fewer than 50% of DD items are Missing | Count from evidence table: `missing_count / total_count < 0.50` |

Record gate results in the report. If all gates pass, proceed to dimension scoring.

---

## Evaluation Axes

| Axis | Name | What It Measures |
|---|---|---|
| Axis 1 | Design Doc Translation | How accurately and completely the design documentation was translated into working code |
| Axis 2 | Code Execution Quality | How well the code is written — buildability, internal quality, and security posture |

> See **Appendix A** for full explanations of each axis.

---

## Evaluation Dimensions

| # | Dimension | Axis | Weight |
|---|---|---|---|
| 1 | Spec Accuracy | Axis 1 | 30% |
| 2 | Spec Completeness | Axis 1 | 25% |
| 3 | Buildability | Axis 2 | 20% |
| 4 | Code Quality | Axis 2 | 15% |
| 5 | Security & Configuration | Axis 2 | 10% |

> **Scoring**: Rate each dimension **1–10**. Final Score = Σ(score × weight) × 10, then apply penalties.

> See **Appendix B** for full descriptions and scoring guidance for each dimension.

---

## Penalty Rules

After computing the raw weighted score, apply these deductions to the overall score. Penalties are cumulative but the score cannot go below 0.

| Penalty | Deduction | Condition |
|---|---|---|
| P1 — Missing DD item | −2 per item | Each DD-specified item marked Missing in evidence table |
| P2 — TODO / stub placeholder | −1 per item | Each `TODO(DD):`, `NotImplementedError`, or empty stub function |
| P3 — Hardcoded secret | −5 per occurrence | Password, API key, or token literal found in source files |
| P4 — No test files | −5 (flat) | Zero test files in the generated repo |
| P5 — Broken imports | −3 per file | Source file imports a module that does not exist in the repo |

> Penalties are recorded in the report with exact counts and file references.

---

## Verdict Thresholds

After penalties, classify the final score:

| Score Range | Verdict | Meaning |
|---|---|---|
| 75–100 | **PASS** | Code is ready for the next pipeline phase |
| 60–74 | **CONDITIONAL PASS** | Usable but has gaps that should be addressed before production use |
| 0–59 | **FAIL** | Code requires significant rework before proceeding |

> A critical gate failure forces **FAIL** regardless of score.

---

## Evaluation Report Template

The agent or skill populates the following sections and produces the final report.

```
# Coding Evaluation Report

**Date:** {{date}}
**Repo:** {{repo_name}}
**Language / Framework:** {{language}}
**Design Document:** {{dd_name}}

---

## Critical Gates

| Gate | Result | Evidence |
|------|--------|----------|
| G1 — Builds | {{PASS/FAIL}} | {{build command output or error}} |
| G2 — Entry Point | {{PASS/FAIL}} | {{entry point file path or "not found"}} |
| G3 — Majority Coverage | {{PASS/FAIL}} | {{missing_count}} / {{total_count}} DD items missing ({{pct}}%) |

**Gate verdict:** {{ALL PASS / GATE FAILURE — score capped at 40}}

---

## Axis 1 — Design Doc Translation

**Summary:**
{{axis1_summary — 2-3 sentences max}}

**Gaps identified:**
{{#axis1_gaps}}
- {{.}}
{{/axis1_gaps}}
{{^axis1_gaps}}
None identified.
{{/axis1_gaps}}

---

## Axis 2 — Code Execution Quality

**Summary:**
{{axis2_summary — 2-3 sentences max}}

**Issues identified:**
{{#axis2_gaps}}
- {{.}}
{{/axis2_gaps}}
{{^axis2_gaps}}
None identified.
{{/axis2_gaps}}

---

## Dimension Scores

| # | Dimension                 | Axis   | Weight | Score (1–10) | Weighted | Rationale (cite file:line or DD section) |
|---|---------------------------|--------|--------|--------------|----------|------------------------------------------|
| 1 | Spec Accuracy             | Axis 1 | 30%    | {{d1_score}} | {{d1_w}} | {{d1_rationale}} |
| 2 | Spec Completeness         | Axis 1 | 25%    | {{d2_score}} | {{d2_w}} | {{d2_rationale}} |
| 3 | Buildability              | Axis 2 | 20%    | {{d3_score}} | {{d3_w}} | {{d3_rationale}} |
| 4 | Code Quality              | Axis 2 | 15%    | {{d4_score}} | {{d4_w}} | {{d4_rationale}} |
| 5 | Security & Configuration  | Axis 2 | 10%    | {{d5_score}} | {{d5_w}} | {{d5_rationale}} |

**Raw Score:** {{raw_score}} / 100

---

## Penalties Applied

| Penalty | Count | Deduction | Details |
|---------|-------|-----------|---------|
| P1 — Missing DD items | {{count}} | −{{total}} | {{list of missing item IDs}} |
| P2 — TODO stubs | {{count}} | −{{total}} | {{file paths}} |
| P3 — Hardcoded secrets | {{count}} | −{{total}} | {{file paths, redacted values}} |
| P4 — No test files | {{0 or 1}} | −{{total}} | {{present/absent}} |
| P5 — Broken imports | {{count}} | −{{total}} | {{file paths}} |

**Total penalty:** −{{penalty_total}}

---

## Final Score & Verdict

| | |
|---|---|
| **Raw Score** | {{raw_score}} / 100 |
| **Penalties** | −{{penalty_total}} |
| **Final Score** | **{{final_score}} / 100** |
| **Verdict** | **{{PASS / CONDITIONAL PASS / FAIL}}** |

---

## Conclusion

{{One-sentence verdict: e.g. "The generated repo faithfully implements 90% of the DD spec with clean, buildable code but is missing auth guards for 3 protected routes — CONDITIONAL PASS at 68/100."}}

---

## Strengths
{{#strengths}}
- {{.}}
{{/strengths}}

---

## Gaps
{{#gaps}}
- {{gap_id}}: {{description}} — {{file path or "not found"}}
{{/gaps}}

---

## Required Fixes (for CONDITIONAL PASS or FAIL)
{{#fixes}}
- [ ] {{actionable fix with specific file/function reference}}
{{/fixes}}
```

---

## Scoring Reference

| Score | Meaning |
|---|---|
| 9–10 | Excellent — fully meets the spec with no errors |
| 7–8 | Good — meets spec with minor, non-critical deviations |
| 5–6 | Partial — notable gaps or deviations that affect functionality |
| 3–4 | Poor — significant gaps across multiple areas |
| 1–2 | Failing — does not meaningfully implement the spec |

---

## Honesty & Verification Rules (Non-Negotiable)

1. **Cite specifically** — Every dimension rationale must reference at least one concrete artefact: `file_path:line_number`, function name, or DD section. "The code is generally clean" is **not acceptable**.

2. **Verify before claiming** — Before stating a file, function, or import exists, confirm it by reading the file. Claims that cannot be verified from the repo are flagged as unsubstantiated and excluded from the score rationale.

3. **No score inflation** — If items are missing, the score reflects it. A score of 8+ for Completeness requires ≤5% of DD items absent. A score of 8+ for Accuracy requires zero critical mismatches.

4. **Missing means missing** — If a DD layer has no corresponding code, it is Missing, not Partial.

5. **TODO stubs are Partial, not Present** — `TODO(DD):` placeholders or `NotImplementedError` are partial implementations. They trigger penalty P2.

6. **Count, don't estimate** — Completeness and accuracy rationales must include actual counts (e.g., "14 of 16 DD items present") not vague language ("most items present").

---
---

# Appendix A — Evaluation Axes Explained

---

## Axis 1 — Design Doc Translation

**What this axis measures:**
How accurately and completely the design documentation was translated into working code. This axis is about output fidelity — does the code do what the spec said it should? It covers correctness of implementation, completeness of coverage, and whether the intent of the design is reflected in what was built.

**Why it matters:**
The design document is the source of truth for what needs to be built. Code that deviates from it — even if well-written — is delivering the wrong thing. This axis measures whether the agent understood the specification and executed it accurately.

**What to look for:**
- Are all components, modules, classes, or functions from the design doc present and correctly named?
- Do data models, contracts, and interfaces match the specification?
- Are described interactions, states, and flows implemented?
- Is anything missing, misinterpreted, or implemented differently from what the doc specifies?

---

## Axis 2 — Code Execution Quality

**What this axis measures:**
Whether the code actually works (builds, runs, resolves imports), is well-written (readable, modular, idiomatic), and is safely configured (no hardcoded secrets, proper env handling, auth implemented).

**Why it matters:**
Code can faithfully implement a spec but still be broken, poorly written, or insecure. This axis ensures that execution quality is assessed separately from fidelity to the spec.

**What to look for:**
- Does the code build and run without errors?
- Are imports valid and dependencies declared?
- Is the code readable and consistently structured?
- Are secrets externalised and auth guards present?
- Does the code demonstrate understanding of the language and its best practices?

---
---

# Appendix B — Evaluation Dimensions Explained

---

## Dimension 1 — Spec Accuracy
**Axis:** Axis 1 | **Weight:** 30%

**What it measures:**
Whether the implemented code correctly reflects what the design document specified — correct naming, correct contracts, correct behaviour, and correct data models.

**Evaluation guidance:**

| Score | Description |
|---|---|
| 9–10 | All implementations precisely match the spec; no correctness errors. 0 mismatches. |
| 7–8 | Most implementations correct; ≤3 minor naming or contract deviations |
| 5–6 | Several components or behaviours implemented incorrectly or with wrong contracts (4–8 mismatches) |
| 3–4 | Significant mismatches between spec and implementation across multiple areas (9+ mismatches) |
| 1–2 | Code does not reflect the design document in meaningful ways |

**What to cite in rationale:** Specific DD section IDs and the corresponding code elements (`file:line`), with mismatch count.

---

## Dimension 2 — Spec Completeness
**Axis:** Axis 1 | **Weight:** 25%

**What it measures:**
Whether everything specified in the design document is present in the code output — nothing is missing, stubbed out without reason, or skipped.

**Evaluation guidance:**

| Score | Description |
|---|---|
| 9–10 | ≥95% of DD items implemented. All layers represented. |
| 7–8 | 85–94% of DD items implemented; missing items are non-critical |
| 5–6 | 70–84% of DD items implemented; several placeholders or missing items |
| 3–4 | 50–69% of DD items implemented; significant portions absent |
| 1–2 | <50% of DD items implemented (also triggers gate G3 failure) |

**What to cite in rationale:** Exact count: "X of Y DD items present" with list of missing item IDs.

---

## Dimension 3 — Buildability
**Axis:** Axis 2 | **Weight:** 20%

**What it measures:**
Whether the generated code compiles, resolves all imports, declares all dependencies, and can be started using standard tooling for its language.

**Evaluation guidance:**

| Score | Description |
|---|---|
| 9–10 | Builds cleanly with zero errors or warnings; all imports resolve; runnable entry point works |
| 7–8 | Builds with minor warnings only; all imports resolve; entry point works |
| 5–6 | Builds after minor manual fixes (1–3 issues); some import or dependency gaps |
| 3–4 | Build fails with multiple errors; several broken imports or missing dependencies |
| 1–2 | Cannot build; fundamental structural issues prevent compilation/execution |

**How to verify:**
1. Run the language-appropriate build command (`npm run build`, `go build ./...`, `pip install -e .`, `dotnet build`, etc.)
2. Check for import/require statements that reference non-existent modules
3. Verify the manifest lists all imported third-party dependencies
4. Attempt to start the application entry point

**What to cite in rationale:** Build command output, specific broken imports with file paths, missing dependency names.

---

## Dimension 4 — Code Quality
**Axis:** Axis 2 | **Weight:** 15%

**What it measures:**
The internal quality of the code itself — readability, modularity, consistency, and adherence to best practices for the language used.

**Evaluation guidance:**

| Score | Description |
|---|---|
| 9–10 | Clean, readable, well-structured; consistent style; proper separation of concerns |
| 7–8 | Generally good quality; minor inconsistencies or style issues |
| 5–6 | Readable but with notable issues — duplicated logic, overly large functions, inconsistent naming |
| 3–4 | Hard to read or maintain; significant structural or quality problems |
| 1–2 | Code quality is poor; difficult to understand or extend |

**Language-agnostic quality checks:**
- Functions and modules have a single, clear responsibility
- Naming is consistent and descriptive throughout
- Error handling is present where appropriate
- No dead code, unreachable branches, or obvious bugs

**What to cite in rationale:** Specific files, functions, or patterns in the code output with `file:line` references.

---

## Dimension 5 — Security & Configuration
**Axis:** Axis 2 | **Weight:** 10%

**What it measures:**
Whether the code handles secrets, environment configuration, and access control correctly — no hardcoded credentials, `.env.example` present, auth guards implemented per the DD.

**Evaluation guidance:**

| Score | Description |
|---|---|
| 9–10 | No hardcoded secrets; `.env.example` present; all DD auth guards implemented; sensitive fields handled per spec |
| 7–8 | No hardcoded secrets; `.env.example` present; minor auth gaps (1–2 unguarded routes) |
| 5–6 | No hardcoded secrets but `.env.example` missing or auth partially implemented |
| 3–4 | Hardcoded secrets found OR auth layer entirely absent despite DD requiring it |
| 1–2 | Multiple hardcoded secrets AND no auth implementation AND no env configuration |

**How to verify:**
1. Grep for hardcoded secrets: `password\s*=\s*['"]`, `apiKey\s*:`, `secret\s*=\s*['"]`, `token\s*=\s*['"]`
2. Check for `.env.example` at repo root
3. Verify auth middleware/guards exist for routes the DD marks as protected
4. Check that sensitive model fields (passwords, tokens) use hashing or encryption

**What to cite in rationale:** Specific file paths for any secrets found, `.env.example` presence, auth guard file paths.
