---
name: dd-generator-eval
description: >
  Evaluate the quality of a Design Document (DD) produced by the dd-generator
  skill against its five inputs (ASD, REDD, TDD, source repo, DD_Template)
  using eight weighted dimensions with critical gates, penalty rules, and
  fabrication detection. Produces a scored evaluation report with a composite
  score and pass/fail verdict. Trigger on phrases like "evaluate the DD",
  "score the design document", "how good is this DD", "review the dd-generator
  output", "assess the DD quality", or any request to measure how well a
  populated DD reflects its source inputs and is ready for code generation.
---

# Design Document (DD) Evaluator

Evaluate a populated Design Document produced by the `dd-generator` skill
against eight weighted dimensions using strict, evidence-based scoring.
Produces a concise evaluation report saved as `DD_EVAL_<RepoName>.md`.

---

## Inputs

| # | Input | Required | Description |
|---|---|---|---|
| 1 | `DD_<RepoName>.md` | Yes | The populated DD under evaluation |
| 2 | `[Technology]-ASD.md` | Yes | Arch Standard Document — the target technology contract |
| 3 | `REDD_<RepoName>.md` | Yes | Reverse-Engineered Design Document — the source system blueprint |
| 4 | `TDD_<RepoName>.md` | Yes | Technical Debt Document — catalogued risks and defects |
| 5 | Source repository | Yes | The original source-code directory |
| 6 | `DD_Template.md` | Yes | The template the DD was generated from. Use bundled asset if not provided |

If any input is missing, ask the user before proceeding.

---

## Reference Files

Before starting, load:

- **`references/dd-eval-dimension-guide.md`** — Full definitions, evidence criteria, penalty rules, and auto-cap thresholds for all eight dimensions. Read in full before scoring.
- **`assets/DD_Eval_Template.md`** — The evaluation report template to populate.

---

## Evaluation Dimensions

Scores are **whole integers only** (1–10). Weights are fixed and sum to 100%.

| ID | Dimension | Weight | Critical | What it measures |
|----|-----------|--------|----------|-----------------|
| D1 | Input Coverage | 20% | Yes | Did the DD extract all relevant content from all five inputs? |
| D2 | Translation Accuracy | 20% | Yes | Are facts, entities, relationships, and logic correctly represented? |
| D3 | Template Adherence | 15% | Yes | Is every template section fully populated with no placeholders remaining? |
| D4 | Source Traceability | 10% | | Can every claim be traced to a specific input via `[Source: ...]` tags? |
| D5 | Synthesis Quality | 12% | | Were all four inputs intelligently reconciled, not treated in isolation? |
| D6 | Clarity & Readability | 8% | | Can a developer act on the DD without consulting the original inputs? |
| D7 | Actionability | 10% | | Can a code-generation agent produce working code from the DD alone? |
| D8 | Insight & Value Add | 5% | | Did the DD surface non-obvious patterns or architectural reasoning? |
| | **Total** | **100%** | | |

---

## Critical Dimension Gate

D1, D2, and D3 are **critical dimensions**. If any critical dimension scores
below **5**, the evaluation **auto-fails** regardless of the composite score:

- Set `GATE_STATUS` = `FAIL`
- Cap composite at **4.0**
- Record which dimension(s) triggered the gate

---

## Fabrication Detection

The DD synthesises content from multiple inputs. Check for **fabricated content**
— claims, entities, rules, or technology choices that do not appear in any input:

1. Sample 10 entity/rule/operation references in the DD. Verify each exists in the REDD.
2. Check all technology choices in DD Section 1.2 against the ASD.
3. Check all TDD mitigations in DD Section 7.4 against actual TDD item IDs.
4. Flag any DD content that cannot be traced to any input as **fabrication**.

**Fabrication penalty:** Each fabricated item deducts 1 point from D2 (Translation Accuracy). If 3+ fabrications are found, D2 is auto-capped at 4.

---

## Step-by-Step Process

### Step 1 — Confirm Inputs

1. Locate `DD_<RepoName>.md` — the document under evaluation.
2. Locate `[Technology]-ASD.md`, `REDD_<RepoName>.md`, `TDD_<RepoName>.md`.
3. Confirm source repository path is accessible.
4. Locate `DD_Template.md` — check the dd-generator skill's `assests/` folder if not provided.
5. Load `references/dd-eval-dimension-guide.md` in full.

---

### Step 2 — Build the Input Baseline

Build an independent inventory from the inputs (not from the DD). This is your ground truth.

**From the REDD:**
- Count L2 entities (list names)
- Count L3 business rules (list RULE-x IDs)
- Count L4 screens (list SCR-xx IDs)
- Count L5 operations (list OP-xx IDs)
- Count L6 roles (list names)

**From the TDD:**
- Count Critical items (list TDD-Dx IDs)
- Count High items (list TDD-Dx IDs)

**From the ASD:**
- Count technology stack rows
- Record mandated folder structure, naming conventions, testing thresholds

**From the source repo:**
- List top-level feature modules/directories
- Note entry points and config files

**From DD_Template.md:**
- Count `##` and `###` section headings
- Count `[placeholder]` strings
- Count "Repeat per…" conditional instructions
- Count Appendix A checkboxes

Record all counts. These are the reference for D1 and D3 scoring.

---

### Step 3 — Read the DD and Build Claims Register

Read `DD_<RepoName>.md` in full. Build a **DD Claims Register**:

- Count entities defined in Section 3.1
- Count rules covered in Section 4.3
- Count screens mapped in Sections 4.1/4.2/5.1
- Count operations covered in Sections 6.1/6.2
- Count roles in Section 7.2
- Count TDD Critical/High items mitigated in Sections 1.3/7.4
- Count ASD tech stack rows in Section 1.2
- Count feature modules in Section 2.2
- Count template sections present
- Count remaining `[placeholder]` strings
- Collect at least 15 checkable claims for spot-checking

---

### Step 4 — Run Fabrication Detection

Execute the fabrication checks described above. Record findings.

---

### Step 5 — Score Each Dimension

Work through all eight dimensions using `references/dd-eval-dimension-guide.md`.

**Scoring rules (non-negotiable):**
- **Whole integers only** (1–10). No half-points.
- Every score requires **at least two specific pieces of evidence** — a DD section reference, input file reference, or specific gap identified.
- Apply **all** penalty deductions and auto-caps from the dimension guide. Do not selectively skip penalties.
- A score of **10 means zero issues** found after thorough checking — not "mostly fine".
- **Do not average across sections** — a single critical failure pulls scores down hard.
- **Bias toward strictness** — when evidence is ambiguous, score lower not higher.

---

### Step 6 — Apply Gates and Calculate Composite

**Step 6a — Check Critical Gate:**
If D1, D2, or D3 < 5 → `GATE_STATUS = FAIL`, cap composite at 4.0.
Otherwise → `GATE_STATUS = PASS`.

**Step 6b — Calculate Composite:**
```
Composite = (D1 × 0.20) + (D2 × 0.20) + (D3 × 0.15) + (D4 × 0.10)
          + (D5 × 0.12) + (D6 × 0.08) + (D7 × 0.10) + (D8 × 0.05)
```

If `GATE_STATUS = FAIL`, cap at 4.0 regardless of calculated value.

**Step 6c — Map to band:**

| Score | Band | Meaning |
|-------|------|---------|
| 9–10 | Exceptional | DD is immediately usable for code generation with no changes |
| 7–8 | Strong | Meets all core criteria; minor gaps only |
| 5–6 | Adequate | Mostly complete; noticeable gaps that should be fixed before code generation |
| 3–4 | Weak | Material omissions or errors; needs significant rework |
| 1–2 | Failing | Cannot be used for code generation as-is |

---

### Step 7 — Populate and Write the Evaluation Report

Use `assets/DD_Eval_Template.md`. Fill every placeholder. Remove the Placeholder Reference section before saving.

Save as:
```
<repo_path>/DD_EVAL_<RepoName>.md
```

Place it in the source repository directory alongside the DD, or as specified by the user.

---

### Step 8 — Print Summary to Console

After saving, print:

```
====================================================
  DD GENERATOR EVAL — <RepoName>
====================================================
  Gate Status:    PASS / FAIL
  Band:           <band name>

  SCORES
  ──────────────────────────────────────────────────
  D1 Input Coverage        (20%)   x / 10
  D2 Translation Accuracy  (20%)   x / 10
  D3 Template Adherence    (15%)   x / 10
  D4 Source Traceability   (10%)   x / 10
  D5 Synthesis Quality     (12%)   x / 10
  D6 Clarity & Readability  (8%)   x / 10
  D7 Actionability         (10%)   x / 10
  D8 Insight & Value Add    (5%)   x / 10
  ──────────────────────────────────────────────────
  COMPOSITE SCORE                  x.xx / 10

  CONCLUSION: <one-sentence verdict>

  Report saved to: <path>
====================================================
```

---

## Honesty Rules (Non-Negotiable)

1. **Cite specifically** — Every rationale must name a concrete artefact: a DD section, REDD layer, TDD item ID, ASD section, or repo file. "The DD is generally well-structured" is not acceptable. "DD Section 4.3 covers 12/14 REDD-L3 rules; RULE-9 and RULE-14 are missing" is acceptable.

2. **No score inflation** — If items are missing or incorrect, the score must reflect it. A score of 8+ requires that at most minor, non-critical items are absent.

3. **Missing means missing** — If a REDD entity has no corresponding DD type definition, it is Missing, not Partial. Do not round up.

4. **Fabrication is worse than omission** — Content invented by the DD that does not appear in any input is scored more harshly than content that was simply omitted.

5. **Verify before trusting** — When the DD claims something comes from a specific input, open that input and check. Do not assume the DD's citations are correct.

6. **Template contract is absolute** — Every `[placeholder]` in DD_Template.md is a contract. Each unresolved placeholder is a D3 failure, regardless of how good the surrounding content is.

---

## Scoring Principles

1. **Score what is present**, not what was attempted.
2. **Every score requires at least two pieces of specific evidence.**
3. **Do not average across sections** — a single critical failure pulls scores down hard.
4. **10 means zero issues** after thorough checking — not "mostly fine".
5. **Penalties are cumulative** — apply every applicable penalty; do not selectively skip.
6. **Auto-caps are hard limits** — if a cap triggers, the dimension cannot exceed the cap.
7. **Bias toward strictness** — when ambiguous, score lower. The goal is to surface issues.
