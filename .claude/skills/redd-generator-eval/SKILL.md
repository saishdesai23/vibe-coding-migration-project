---
name: redd-generator-eval
description: >
  Evaluate the quality of a REDD (Reverse-Engineered Design Document) produced
  by the redd-generator skill. Use this skill whenever the user wants to assess,
  score, grade, review, or measure the output of a REDD generation run. Trigger
  on phrases like "evaluate the REDD", "score the REDD output", "how good is
  this REDD", "review the generated design document", "check the redd-generator
  output", or any request to measure quality of a populated REDD_<Name>.md file.
  Also trigger when the user provides both a generated REDD file and the source
  repository or template it was derived from.
---

# REDD Generator Evaluator

Evaluate a populated REDD document produced by the `redd-generator` skill against
eight weighted dimensions using strict, evidence-based scoring. Produces a concise
scored evaluation report saved as `REDD_Eval_<RepoName>.md` in the repository root.

---

## Inputs

| Input | Required | Description |
|---|---|---|
| `REDD_<RepositoryName>.md` | ✅ Required | The populated REDD document under evaluation |
| Code repository | ✅ Required | The same repository used to generate the REDD — used to verify claims |
| `REDD_Template.md` | Optional | Used to check template adherence (D3). Use bundled asset if not provided |

If the populated REDD or the code repository is missing, ask the user to provide them before proceeding.

---

## Reference Files

Before starting, load the dimension definitions:

- **`references/eval-dimension-mapping.md`** — Full definitions, evidence criteria, penalty rules, and auto-cap thresholds for all eight evaluation dimensions. Read in full before scoring any dimension.

---

## Evaluation Dimensions

Scores are on a 1–10 scale (whole integers only). Weights are fixed.

| ID | Dimension | Weight | Critical | What it measures |
|----|-----------|--------|----------|-----------------|
| D1 | Input Coverage | 20% | ✅ | Did the REDD capture everything in the repository? |
| D2 | Translation Accuracy | 20% | ✅ | Are all facts, entities, and logic correctly represented? |
| D3 | Template Adherence | 15% | ✅ | Is every template section fully and correctly populated? |
| D4 | Source Traceability | 12% | | Can every claim be traced to a specific file or section? |
| D5 | Synthesis Quality | 12% | | Are cross-layer connections and conflicts handled coherently? |
| D6 | Clarity & Readability | 10% | | Is the document usable by its intended audience without the source? |
| D7 | Insight & Value Add | 7% | | Does the REDD surface non-obvious risks or patterns? |
| D8 | Actionability | 4% | | Can a developer immediately build from this document? |

---

## Critical Dimension Gate

D1, D2, and D3 are **critical dimensions**. If any critical dimension scores below **5**, the evaluation **auto-fails** regardless of the composite score. The report must state which critical dimension(s) triggered the gate and the composite is capped at **4.0**.

---

## Step-by-Step Process

### Step 1 — Confirm Inputs

1. Locate the populated `REDD_<RepositoryName>.md` file.
2. Confirm the code repository path is accessible.
3. Locate `REDD_Template.md` — check the `assets/` folder if not provided by the user.
4. Load `references/eval-dimension-mapping.md` in full before proceeding.

---

### Step 2 — Survey the Repository (Build Ground Truth)

Run a structural scan of the repository to build an independent picture of what the REDD *should* contain. This is your ground truth for scoring D1 and D2.

```
find <repo_path> -type f | sort
```

Build a **Ground Truth Inventory** by identifying independently:
- All source modules, their types, and purposes — count them
- All entities and data models — list them by name
- All entry points and configuration files
- All external dependencies and service connections
- All screens/UI files — list them by name
- All service operations — list them by name
- All test files and test coverage
- Security-relevant patterns: hardcoded credentials, unsanitised inputs, missing auth checks

**Do not rely on what the REDD says — derive this list from the code directly.**

Record your ground truth counts:
- Total source files: ___
- Total entities: ___
- Total screens/UI: ___
- Total operations: ___
- Total business rules identified: ___

These counts are the baseline for D1 scoring.

---

### Step 3 — Read the REDD

Read the populated `REDD_<RepositoryName>.md` in full. As you read, build a **REDD Claims Register**:
- Count: entities documented, screens documented, operations documented, rules documented
- Sections that appear complete vs. sections with remaining `[bracket]` placeholders
- Claims that can be spot-checked against the repository (collect at least 15 checkable claims)
- Cross-references between layers (e.g., `→ L3.RULE-1`, `→ L5.OP-02`)
- Any source-language syntax appearing outside Section 2.4
- Any technology-specific names appearing outside Section 1.4

---

### Step 4 — Score Each Dimension

Work through all eight dimensions. For each one, consult
`references/eval-dimension-mapping.md` for the full evidence criteria, penalty rules, and auto-cap thresholds.

**Scoring rules:**
- Whole integers only (1–10). No half-points.
- Every score requires at least two specific pieces of evidence.
- Apply penalty deductions and auto-caps as defined in the dimension mapping.
- A score of 10 means zero issues found after thorough checking — not "mostly fine".
- Do not average across sections — a single critical failure should pull scores down hard.

#### D1 — Input Coverage (20%) — CRITICAL

Compare your Ground Truth Inventory (Step 2) against REDD Claims Register (Step 3):
- Calculate coverage ratio: `(items in REDD) / (items in ground truth)` for each category
- Count source modules listed in INVENTORY vs. modules actually present in the repo
- Check every entity found in the code appears in Layer 2
- Check every screen/UI file appears in Layer 4
- Check every service operation appears in Layer 5
- Flag anything present in the code but absent from the REDD

**Evidence to cite:** specific files or entities found in repo but missing from REDD, plus coverage ratios.

---

#### D2 — Translation Accuracy (20%) — CRITICAL

Spot-check **at least 10 claims** in the REDD directly against source files. Select claims across all layers — do not cluster checks in a single layer:
- At least 3 entity attribute/type checks (Layer 2 vs. source)
- At least 3 business rule logic checks (Layer 3 pseudocode vs. source)
- At least 2 operation signature checks (Layer 5 vs. source)
- At least 2 screen/action checks (Layer 4 vs. source)

For each check, verify:
- Entity attributes and types match what is declared in the code
- Business rules match the actual logic in service/handler methods
- Pseudocode logic matches the actual control flow — watch for inverted logic
- Operation inputs/outputs match actual function signatures
- Error codes match actual error handling in the code

Flag any misrepresentation, misnamed entity, wrong value, or inverted logic.

**Evidence to cite:** specific REDD claim vs. actual code location and value. Report as `checked: X, correct: Y, error rate: Z%`.

---

#### D3 — Template Adherence (15%) — CRITICAL

Compare the REDD structure against `REDD_Template.md` section by section:
- Every section heading present and in correct order
- No `[bracket]` placeholders remaining (or correctly marked `[Not found in codebase]`)
- All required block formats used: `ENTITY:`, `RULE-n:`, `SCREEN: SCR-nn`, `OPERATION: OP-nn`
- All pseudocode in `PROCEDURE...BEGIN...END` format
- Quality Gates Checklist items satisfied
- Document Metadata table populated

**Evidence to cite:** specific section or field that is missing, incomplete, or malformed.

---

#### D4 — Source Traceability (12%)

Assess whether claims can be traced back to source:
- Do Layer 3 RULE blocks cite a `Source:` module and method name?
- Do Layer 4 SCREEN blocks cite a `Source Module:`?
- Do Layer 5 OPERATION blocks cite `Invoked from:`?
- Are cross-layer references using `(→ Lx.Identifier)` notation consistently?
- Are gaps explicitly flagged rather than silently omitted?

**Evidence to cite:** specific blocks lacking source attribution, plus ratio of attributed vs. total blocks.

---

#### D5 — Synthesis Quality (12%)

Assess coherence across layers:
- Do Layer 4 ACTIONs reference the correct Layer 3 RULEs and Layer 5 OPs?
- Do Layer 5 OPs reference the correct Layer 2 entities?
- Does Layer 6 access control matrix cover all Layer 5 operations?
- Does Layer 7 test catalogue cover all Layer 3 rules and Layer 5 error codes?
- Are conflicts or gaps between layers surfaced rather than silently resolved?

**Evidence to cite:** specific missing cross-reference or unresolved conflict between layers.

---

#### D6 — Clarity & Readability (10%)

Assess whether a developer unfamiliar with the codebase can use this document:
- Are pseudocode blocks free of source-language syntax?
- Are all canonical types used correctly (no raw language types in body text)?
- Are entity and operation descriptions in plain English?
- Is the document free of contradictions or ambiguous statements?
- Would a developer new to this codebase understand each section without needing to open any source file?

**Evidence to cite:** specific passages that are ambiguous, contradictory, or require source knowledge to interpret.

---

#### D7 — Insight & Value Add (7%)

Assess whether the REDD goes beyond mechanical extraction:
- Are non-obvious security risks called out in L1.7 and L6.4?
- Are data quality risks in L2.5 specific and actionable (not generic)?
- Does L1.3 provide genuine analysis of the layer separation quality?
- Does L1.6 give a meaningful recommended architecture, not just a copy of the current structure?
- Are edge cases in L7.4 derived from real boundary conditions in the code?

**Evidence to cite:** specific sections where mechanical extraction missed an opportunity for genuine insight.

---

#### D8 — Actionability (4%)

Assess whether the document is immediately usable as a reimplementation contract:
- Could a developer implement Layer 2 entities from the document alone?
- Could a developer implement Layer 5 operations from pseudocode alone?
- Are all error codes defined with conditions and recovery paths?
- Are Layer 7 tests specific enough to implement without consulting the original code?
- Is there anything in the document a developer would need to ask a question about before starting?

**Evidence to cite:** specific sections that would require clarification before implementation.

---

### Step 5 — Apply Gates and Calculate Composite Score

**Step 5a — Check Critical Dimension Gate:**
If D1, D2, or D3 is below 5, the evaluation auto-fails:
- Set `GATE_STATUS` = `FAIL`
- Cap composite at 4.0
- Record which dimension(s) triggered the gate

Otherwise set `GATE_STATUS` = `PASS`.

**Step 5b — Calculate Composite:**
```
Composite = (D1 × 0.20) + (D2 × 0.20) + (D3 × 0.15) + (D4 × 0.12)
          + (D5 × 0.12) + (D6 × 0.10) + (D7 × 0.07) + (D8 × 0.04)
```

If `GATE_STATUS` = `FAIL`, cap the composite at 4.0 regardless of calculated value.

**Step 5c — Map to scoring band:**

| Score | Band |
|-------|------|
| 9–10 | Exceptional — immediately usable, no changes needed |
| 7–8 | Strong — meets all core criteria, minor gaps only |
| 5–6 | Adequate — mostly complete, noticeable gaps or inaccuracies |
| 3–4 | Weak — material omissions or errors, needs significant rework |
| 1–2 | Failing — does not meet task intent, cannot be used as-is |

---

### Step 6 — Populate the Evaluation Report

Use the template in `assets/Document_Evaluation_Template.md`. Fill every
placeholder as defined in the Placeholder Reference table within that template.

Fixed values for this skill:

| Placeholder | Value |
|---|---|
| `{{TASK_NAME}}` | `REDD Generation` |
| `{{TASK_DEFINITION}}` | `Produce a language-agnostic Reverse-Engineered Design Document from a code repository, populating all seven layers of REDD_Template.md so that a developer with no knowledge of the source language can fully reimplement the system from the document alone.` |
| `{{MARKDOWN_FILE}}` | `not provided` |
| `{{MARKDOWN_PRESENT}}` | `not provided` |
| `{{CODE_REPO}}` | Name of the repository directory |
| `{{CODE_REPO_PRESENT}}` | `✅ Yes` |
| `{{OUTPUT_FILE}}` | `REDD_<RepositoryName>` |

Group strengths and improvement areas by severity:
- **Strengths:** Exceptional / Notable / Solid
- **Improvement Areas:** Critical / Moderate / Minor

Remove the Placeholder Reference section before saving the final report.

---

### Step 7 — Write Output

Save the completed evaluation report to the repository root:

```
<repo_path>/REDD_Eval_<RepoName>.md
```

**Rules:**
- Always write to the repository root — never to the skill directory or assets folder.
- Confirm the resolved output path before writing: `"Writing evaluation to: <full_path>/REDD_Eval_<RepoName>.md"`
- If the user provided an explicit output path, use that instead.

---

## Scoring Principles

1. **Score what is present**, not what was attempted.
2. **Every score requires at least two pieces of specific evidence** — a file name, a section reference, a quoted claim, or a missing item identified in the repo survey.
3. **Do not average across sections** — a single critical failure (e.g., all Layer 3 pseudocode in source-language syntax) should pull D3 and D6 scores down significantly.
4. **10 means zero issues** found in that dimension after thorough checking — not "mostly fine".
5. **Penalties are cumulative** — apply every applicable penalty from eval-dimension-mapping.md; do not selectively skip penalties.
6. **Auto-caps are hard limits** — if a cap rule triggers, the dimension cannot score above the cap regardless of other evidence.
7. **Verify before trusting** — when the REDD claims something exists in the code, open the file and check. Do not assume the REDD is correct.
8. **Bias toward strictness** — when evidence is ambiguous, score lower not higher. The goal is to surface issues, not to validate the REDD.
