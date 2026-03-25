---
name: code-generator-eval
description: >
  Evaluate the output of the code-generator skill against its source Design Document
  using a structured two-axis, five-dimension scoring framework. Use this skill
  whenever the user wants to assess, grade, score, review, or quality-check code
  that was generated from a design document — especially output from the
  code-generator skill. Trigger on phrases like "evaluate the generated code",
  "score the code against the DD", "review the code-generator output", "how well
  does the code match the design doc", "run an eval on the repo", or any request
  that pairs a generated codebase with a design document for quality assessment.
  Always use this skill when the user mentions evaluation, scoring, or grading of
  code-generator results.
---

# Code Generator Eval

Produce a structured evaluation report that scores a generated code repository against
its source Design Document (DD) across two axes and five weighted dimensions.

The scoring framework is defined in `assets/Coding_Evaluation_Template.md`.
Read that file before beginning any evaluation.

---

## Inputs

| Input | Required | Description |
|---|---|---|
| Generated repo path | Yes | Path to the repo produced by the code-generator skill (named `<RepoName>-<tech>`) |
| Design Document | Yes | The `DD_<RepoName>` file — either inside the generated repo root or in the source repo |

If either the generated repo or the DD cannot be located, ask the user before proceeding.

---

## Reference Files

Load before evaluating:

- **`assets/Coding_Evaluation_Template.md`** — Full framework: axes, dimensions, weights,
  scoring guidance, and the report template to populate. Read this file in full before
  starting.
- **`references/eval-checklist.md`** — Per-layer evidence checklist. Use this to
  systematically gather evidence from the generated repo before scoring.

---

## Step-by-Step Process

### Step 1 — Load the Framework

Read `assets/Coding_Evaluation_Template.md` in full. Internalise:
- The two axes (Design Doc Translation, Code Execution Quality)
- The five dimensions and their weights (30 / 25 / 20 / 15 / 10)
- The three critical gates (G1–G3) and their auto-fail consequences
- The five penalty rules (P1–P5) and their deductions
- The verdict thresholds (PASS ≥75, CONDITIONAL PASS 60–74, FAIL <60)
- The honesty & verification rules: every rationale must cite `file:line` or DD
  section — no generic rationales. Verify files exist before claiming they do.

---

### Step 2 — Locate Inputs

1. Find the DD file inside the generated repo root (it was copied there by code-generator):
   ```bash
   find <generated_repo> -maxdepth 2 -iname "DD_*" | head -5
   ```
2. Survey the generated repo structure:
   ```bash
   find <generated_repo> -type f | sort | grep -v -E "\.git|node_modules|__pycache__|dist|target"
   ```
3. Note the language / framework from the repo name suffix (`-python`, `-typescript`, etc.)
   and confirm from the manifest file.

---

### Step 3 — Read the Design Document

Parse the DD fully. Build a numbered checklist of everything the DD specifies:

| DD Layer | Items to check off |
|---|---|
| Layer 1 — System Overview | Entry point, architecture style, dependencies |
| Layer 2 — Data Models | All entities and their fields / types |
| Layer 3 — Business Logic | All rules (RULE-xx identifiers) and state transitions |
| Layer 4 — API / UI / CLI | All screens, routes, or commands (OP-xx identifiers) |
| Layer 5 — Persistence | All repository operations per entity |
| Layer 6 — Auth & Security | Roles, guards, sensitive data handling |
| Layer 7 — Tests | Unit test cases and E2E journeys |

Count the total number of DD items. This count is used for gate G3 and dimension scoring.

Consult `references/eval-checklist.md` for the full per-layer evidence guide.

---

### Step 4 — Evaluate Critical Gates

Before gathering detailed evidence, check the three critical gates:

**G1 — Builds:** Run the appropriate build command for the detected language:
- TypeScript/JavaScript: `npm install && npm run build` (or `npx tsc --noEmit`)
- Python: `pip install -e . 2>&1` or `python -c "import <package>"`
- Go: `go build ./...`
- Java: `mvn compile` or `gradle build`
- C#: `dotnet build`
- Rust: `cargo build`

Record the full command and whether it succeeded or failed.

**G2 — Entry Point:** Verify a runnable entry point exists by globbing for
`main.*`, `app.*`, `index.*`, `program.*`, or the manifest's declared entry.

**G3 — Majority Coverage:** Using the DD item count from Step 3, do a quick scan
to confirm that ≥50% of items have corresponding code files. A detailed item-by-item
check happens in Step 5, but this gate catches catastrophic under-delivery early.

If any gate fails: record the failure, set the score cap to 40, and continue the
evaluation (all dimensions are still scored for diagnostic value, but the final
score cannot exceed 40).

---

### Step 5 — Gather Evidence

For each DD item in the checklist, inspect the generated code and record:
- **Present** — implemented correctly, `file_path:line_number` and function/class name noted
- **Partial** — present but with deviations from the DD spec (describe deviation)
- **Missing** — specified in DD but absent from the generated repo
- **Extra** — present in code but not specified in DD (not penalised)

**Verification rule:** Before marking an item as Present, read the actual file to
confirm it exists and contains the expected implementation. Do not rely on file
listings alone.

Also gather penalty evidence:
- Count TODO stubs: `grep -r "TODO(DD)\|NotImplementedError\|todo!\|unimplemented!" <repo>`
- Check for hardcoded secrets: `grep -rn "password\s*=\s*['\"]" <repo>`, etc.
- Check for broken imports: verify that import/require statements reference existing files
- Check for test files: glob for `test_*`, `*.test.*`, `*_test.*`, `spec/`, `__tests__/`

Do not score yet — evidence gathering comes first.

---

### Step 6 — Score Each Dimension

Using the evidence gathered, score each dimension 1–10 per the guidance in
`assets/Coding_Evaluation_Template.md` Appendix B.

**Dimension scoring quick-reference:**

| # | Dimension | Axis | Weight | Key question |
|---|---|---|---|---|
| 1 | Spec Accuracy | Axis 1 | 30% | Are implemented items correct per the spec? |
| 2 | Spec Completeness | Axis 1 | 25% | Is everything from the DD present? (use exact counts) |
| 3 | Buildability | Axis 2 | 20% | Does it compile, resolve imports, and start? |
| 4 | Code Quality | Axis 2 | 15% | Is the code readable, modular, idiomatic? |
| 5 | Security & Configuration | Axis 2 | 10% | No secrets, .env.example present, auth guards in place? |

**Scoring rules:**
- Spec Completeness score must be derived from the actual percentage: if 14 of 16
  items are present (87.5%), the score is 7–8, not 9–10.
- Buildability score of 9+ requires a clean build with zero errors.
- Security score of 7+ requires zero hardcoded secrets.

**Weighted score calculation:**

```
raw_score = Σ(score × weight) × 10
```

Example: scores of 8, 7, 9, 7, 6 →
(8×0.30) + (7×0.25) + (9×0.20) + (7×0.15) + (6×0.10) = 7.60 → raw = 76.0 / 100

---

### Step 7 — Apply Penalties

Count each penalty condition from the evidence gathered in Step 5:

```
penalty_total = (missing_items × 2) + (todo_stubs × 1) + (hardcoded_secrets × 5)
              + (no_tests × 5) + (broken_imports × 3)
final_score   = max(0, raw_score − penalty_total)
```

If a critical gate failed in Step 4: `final_score = min(final_score, 40)`

---

### Step 8 — Determine Verdict

| Final Score | Verdict |
|---|---|
| ≥ 75 | **PASS** |
| 60–74 | **CONDITIONAL PASS** |
| < 60 | **FAIL** |
| Any (gate failed) | **FAIL** (capped at 40) |

Write a one-sentence conclusion that states: what percentage of the DD was implemented,
the most significant gap (if any), and the verdict with score. Keep it under 30 words.

---

### Step 9 — Write the Evaluation Report

Populate the report template from `assets/Coding_Evaluation_Template.md` with all
gathered evidence, gate results, scores, penalties, and verdict. Save the completed
report as:

```
EVAL_<RepoName>-<tech>_<YYYYMMDD>.md
```

Place the file in the **main directory** (same level as the generated repo, one level
above the source repo):

```bash
# e.g. main dir is /home/claude/projects
# generated repo is /home/claude/projects/MyApp-python
# report goes to:
/home/claude/projects/EVAL_MyApp-python_20260325.md
```

The report must include all sections from the template:
- Critical gate results
- Axis 1 and Axis 2 summaries (2–3 sentences each, with specific gap callouts)
- Dimension scores table with rationale citing `file:line` or DD sections
- Penalties table with exact counts and file references
- Final score and verdict
- One-sentence conclusion
- Strengths (minimum 2 items)
- Gaps (all Missing or Partial items, with file references)
- Required Fixes (actionable checklist for CONDITIONAL PASS or FAIL verdicts)

---

### Step 10 — Print Summary to Console

After saving the report, print a concise summary:

```
====================================================
  CODE GENERATOR EVAL — <RepoName>-<tech>
====================================================
  Date:           <date>
  Design Doc:     DD_<RepoName>
  Language:       <language>

  GATES
  ──────────────────────────────────────────────
  G1 Builds              PASS / FAIL
  G2 Entry Point         PASS / FAIL
  G3 Majority Coverage   PASS / FAIL

  DIMENSION SCORES
  ──────────────────────────────────────────────
  Spec Accuracy           (30%)   x / 10
  Spec Completeness       (25%)   x / 10
  Buildability            (20%)   x / 10
  Code Quality            (15%)   x / 10
  Security & Config       (10%)   x / 10
  ──────────────────────────────────────────────
  Raw Score                       xx.x / 100
  Penalties                      −xx
  ──────────────────────────────────────────────
  FINAL SCORE                     xx.x / 100
  VERDICT                         PASS / CONDITIONAL PASS / FAIL

  CONCLUSION: <one-sentence conclusion>

  Report saved to: <path>
====================================================
```

---

## Honesty & Verification Rules (Non-Negotiable)

These rules apply to every evaluation produced by this skill:

1. **Cite specifically** — Every dimension rationale must name at least one concrete
   artefact: `file_path:line_number`, function name, class name, or DD section reference.
   "The code is generally clean" is **not acceptable**. "Functions in
   `src/services/user_service.py:12-45` follow single-responsibility and are under 30
   lines each" is acceptable.

2. **Verify before claiming** — Before stating that a file, function, or import exists,
   read the actual file to confirm. Claims that cannot be verified from the repo are
   flagged as unsubstantiated and excluded from score rationale.

3. **No score inflation** — If items are missing or incorrect, the score must reflect it.
   A score of 8+ for Completeness requires ≤5% of DD items absent. A score of 8+ for
   Accuracy requires zero critical mismatches.

4. **Count, don't estimate** — Completeness and accuracy rationales must include actual
   counts (e.g., "14 of 16 DD items present") not vague language ("most items present").

5. **Missing means missing** — If a DD layer has no corresponding code, it is Missing,
   not Partial. Do not round up.

6. **TODO stubs count as Partial, not Present** — Code files with `TODO(DD):` placeholders
   or `NotImplementedError` implement part of the spec. They are Partial and trigger
   penalty P2.

---

## Edge Cases

| Situation | Action |
|---|---|
| DD not found in generated repo | Search source repo; if still missing, note in report as a finding and use the user-supplied DD |
| Generated repo does not compile | Gate G1 fails → score capped at 40; continue full evaluation for diagnostic value |
| No entry point | Gate G2 fails → score capped at 40; continue evaluation |
| >50% DD items missing | Gate G3 fails → score capped at 40; continue evaluation |
| DD section was marked incomplete by code-generator | Note in report; score Completeness accordingly; do not penalise Accuracy for what was never specced |
| Multiple DDs present | Ask user which DD is the authoritative spec |
| No test files at all | Layer 7 Missing; penalty P4 (−5) applied; noted in Gaps |
| Hardcoded secrets found | Penalty P3 (−5 each) applied; noted in Gaps with file paths (values redacted) |
| Multiple gate failures | Score still capped at 40 (cap does not stack); all failures listed in report |
