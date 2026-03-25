---
name: tdd-generator-eval
description: Evaluate the quality of a populated Technical Debt Document (TDD) produced by the tdd-generator skill. Use this skill whenever the user wants to score, assess, review, grade, or evaluate a TDD output against the source repository and/or template. Trigger on phrases like "evaluate the TDD", "score the technical debt document", "how good is this TDD", "review the tdd-generator output", "assess the TDD quality", or any request that involves judging how well a populated TDD reflects its source repository. Also trigger when both a completed TDD markdown file and a code repository are present and the user asks for feedback, a rating, or a quality check.
---

# TDD Generator Evaluator

Evaluates the quality of a `TDD_<RepoName>.md` file produced by the `tdd-generator` skill. Produces a concise evaluation report with a composite score, hard-fail gate checks, ranked issues, and a pass/fail verdict.

---

## Inputs

| Input | Description |
|-------|-------------|
| **`TDD_<RepoName>.md`** | The populated TDD output under evaluation — required |
| **Code repository** | The source repository the TDD was generated from — required for accuracy checking |
| **`TDD_Template.md`** | The template used — defaults to `assets/TDD_Template.md` bundled with `tdd-generator` if not provided |

---

## Output

A filled **`TDD_Eval_<RepoName>.md`** — a completed instance of `assets/Document_Evaluation_Template.md` containing:
- Scorecard with all 8 dimensions, scores, and one-sentence evidence
- Composite score with PASS / BORDERLINE / FAIL verdict
- Hard-fail gate status (3 gates)
- Top 3 strengths
- Up to 5 ranked issues with severity and fix
- 2–3 sentence conclusion on fitness for downstream use

---

## Scoring Rules

### Composite Formula

```
Composite = (D1×0.20) + (D2×0.20) + (D3×0.15) + (D4×0.12)
          + (D5×0.12) + (D6×0.10) + (D7×0.07) + (D8×0.04)
```

### Pass/Fail Threshold

| Band | Score Range | Meaning |
|------|--------:|---------|
| **PASS** | 7.50–10.00 | Fit for downstream use by DD generator without rework |
| **BORDERLINE** | 5.00–7.49 | Usable with targeted fixes listed in the issues table |
| **FAIL** | 0.00–4.99 | Requires regeneration or major rework before use |

### Hard-Fail Gates

These gates **cap the composite score** regardless of other dimensions. Check all five before calculating the final composite.

| Gate | Trigger | Effect |
|------|---------|--------|
| **G1 — Accuracy floor** | D2 < 5.0 | Composite capped at 4.99 (auto-FAIL) |
| **G2 — Template floor** | D3 < 5.0 | Composite capped at 4.99 (auto-FAIL) |
| **G3 — Fabrication** | Any spot-check `incorrect` verdict on a high-confidence TDD claim | D2 capped at 5.5 (apply before composite) |
| **G4 — Traceability floor** | D4 < 4.0 | Composite capped at 5.50 |
| **G5 — Synthesis floor** | D5 < 4.0 | Composite capped at 5.50 |

**Gate application order:** G3 first (may reduce D2), then calculate composite, then apply G1/G2/G4/G5 caps (use the lowest cap if multiple trigger).

### Mandatory Deduction Rules

All deductions in `references/eval-dimension-mapping.md` are **exact, not approximate**. The evaluator must apply them mechanically as stated — no judgment, no rounding, no waiving. Deductions are cumulative and reduce the score from the ceiling set by the threshold table. The final score for any dimension cannot go below **0.0**. Round to one decimal place.

---

## Step-by-Step Process

### Step 1 — Locate Inputs

```bash
TDD_FILE=$(ls TDD_*.md 2>/dev/null | grep -v "Template\|Eval" | head -1)
echo "TDD file: $TDD_FILE"
ls -la
```

Read the TDD file in full. Read `assets/Document_Evaluation_Template.md` to understand all placeholders. Read `references/eval-dimension-mapping.md` to understand scoring thresholds and mandatory deductions.

---

### Step 2 — Run Both Scripts (Mechanical Pass)

Run both scripts. Their JSON output determines starting scores for D1–D5. **Do not score any dimension before reading both script outputs.**

**Script 1 — Completeness + Priority Score verification → feeds D1, D3, D5**

```bash
python scripts/check_tdd.py "$TDD_FILE"
```

Record from this output:
- `score_guidance.D1_indicative_band` → starting ceiling for D1
- `score_guidance.D3_indicative_band` → starting ceiling for D3
- `score_guidance.priority_score_formula_errors` → count for D5 deductions
- `d1_signals.file_line_references` → count for D4 threshold
- `d3_signals.unfilled_placeholder_count` → count for D3 deductions
- `d3_signals.missing_dimensions` → count for D1 and D3 deductions

**Script 2 — Repo spot-check → feeds D2, D4**

```bash
python scripts/spot_check_repo.py "$TDD_FILE" .
```

Record from this output:
- `summary.incorrect` → **hard count** for D2 ceiling (0=9-10, 1=6.5 cap, 2=4.5 cap, 3+=2.5 cap)
- `summary.unverifiable` → each costs −0.5 on D2
- `summary.confirmed` → supports D2/D4
- Each `checks[]` entry → specific evidence to cite
- **Check G3**: any `incorrect` verdict on a claim the TDD stated confidently → D2 capped at 5.5

---

### Step 3 — Score Mechanical Dimensions (D1, D2, D3, D4, D5)

Apply thresholds and mandatory deductions from `references/eval-dimension-mapping.md` exactly as written.

**D1 — Input Coverage:** Start from `D1_indicative_band` ceiling. Apply deductions: −1.0 per missing dimension, −0.5 per generic phrase, −1.0 if §7B is thin, −0.5 per D11/D12 without repo-specific evidence.

**D2 — Translation Accuracy:** Start from spot-check `incorrect` count ceiling. Apply deductions: −1.5 per `incorrect` verdict, −0.5 per Priority Score formula error, −1.0 per phantom `file:line` reference (max −3.0). Apply G3 cap if triggered.

**D3 — Template Adherence:** Start from `D3_indicative_band` ceiling. Apply deductions: −0.3 per unfilled placeholder, −1.5 per missing top-level section, −0.5 per missing dimension, −0.5 per missing Top 10 row (max −2.0), −0.5 per missing Matrix row (max −2.0), −1.0 per missing horizon.

**D4 — Source Traceability:** Use `file_line_references` count for ceiling. Apply deductions: −1.0 per `unverifiable` spot-check with no citation, −1.5 if D7/D9 assert vulnerabilities without `file:line`.

**D5 — Synthesis Quality:** Count formula errors + consistency violations. Check: Executive Summary vs §4 alignment, §5 ordering, §6 horizon placement, Key Dependency Chain causality. Apply: −0.5 per formula error, −1.0 per misclassified horizon item, −0.5 per misordered §5 row, −1.0 per Executive Summary mismatch, −1.5 if dependency chain is just a sorted list.

---

### Step 4 — Score Judgement Dimensions (D6, D7, D8)

Read three full dimension sections (D2, D9, and one other) plus the Top 10 Findings table and §6 Horizon 1.

**D6 — Clarity & Readability:** Sample 5 findings across the sections you read. Count how many have all three parts (What + Why + Where). Use the threshold table. Apply deductions for vague language, padding, and generic Executive Summary bullets.

**D7 — Insight & Value Add:** Count non-obvious insights (cascade risks, hidden dependencies, aggregate quantifications, systemic root causes). Use the threshold table. Deduct for generic recommendations and non-causal dependency chains.

**D8 — Actionability:** Check all Horizon 1 items for the 5 required parts (verb, file, definition of done, effort, prerequisite). Use the percentage threshold table. Deduct for unactionable items and §5 column problems.

---

### Step 5 — Calculate Composite and Apply Gates

```
1. Apply G3 cap to D2 if triggered (D2 ≤ 5.5)
2. Calculate: Composite = (D1×0.20) + (D2×0.20) + (D3×0.15) + (D4×0.12)
                        + (D5×0.12) + (D6×0.10) + (D7×0.07) + (D8×0.04)
3. Apply gate caps (use LOWEST cap if multiple trigger):
   - G1: if D2 < 5.0 → Composite = min(Composite, 4.99)
   - G2: if D3 < 5.0 → Composite = min(Composite, 4.99)
   - G4: if D4 < 4.0 → Composite = min(Composite, 5.50)
   - G5: if D5 < 4.0 → Composite = min(Composite, 5.50)
4. Determine band: ≥ 7.50 = PASS, 5.00–7.49 = BORDERLINE, < 5.00 = FAIL
```

---

### Step 6 — Write the Evaluation Report

Fill every `{{placeholder}}` in `assets/Document_Evaluation_Template.md` and save as `TDD_Eval_<RepoName>.md`.

**Fixed placeholder values:**

| Placeholder | Value |
|-------------|-------|
| `{{OUTPUT_FILE}}` | TDD filename under evaluation (without `.md`) |
| `{{CODE_REPO}}` | Name of the repository directory |
| `{{EVAL_DATE}}` | Today's date in YYYY-MM-DD format |
| `{{D1_SCORE}}`–`{{D8_SCORE}}` | Scores from Steps 3–4 (1–10, 0.5 increments) |
| `{{D1_WEIGHTED}}`–`{{D8_WEIGHTED}}` | Score × weight, 2 decimal places |
| `{{D1_EVIDENCE}}`–`{{D8_EVIDENCE}}` | One sentence citing specific script output or TDD content |
| `{{COMPOSITE_SCORE}}` | Final composite after gate caps, 2 decimal places |
| `{{RESULT_BAND}}` | `PASS`, `BORDERLINE`, or `FAIL` |
| `{{GATE_STATUS}}` | If any gate triggered: "**Gate G[N] triggered:** [explanation]". If none: "No hard-fail gates triggered." |
| `{{G1_STATUS}}`–`{{G5_STATUS}}` | `PASS` or `TRIGGERED — [detail]` |
| `{{STRENGTHS}}` | Exactly 3 bullet points, each one sentence citing evidence |
| `{{ISSUES_TABLE}}` | Up to 5 rows: `\| # \| Severity \| Dimension \| Issue \| Fix \|`, ranked CRITICAL → MAJOR → MINOR |
| `{{CONCLUSION}}` | 2–3 sentences: (1) what the TDD got right, (2) what must be fixed, (3) whether it is fit for use by the DD generator |

**Evidence rules:** Every evidence cell must cite a specific script output (e.g. "spot-check: 1 incorrect verdict on runtime version") or specific TDD content (section name, file:line, quoted claim, count). Generic evidence like "generally accurate" is not acceptable.

**Issue table rules:** Each issue row must state:
- **Severity**: CRITICAL (missing/fabricated content, broken formula), MAJOR (weak evidence, generic recommendations), or MINOR (clarity, formatting)
- **Dimension**: Which D# is affected
- **Issue**: What is wrong, citing the specific section
- **Fix**: What the correct content should be

**Remove the Placeholder Reference section** from the template before saving.

---

### Step 7 — Save the Output

```bash
REPO_NAME=$(basename "$(pwd)")
OUTPUT="TDD_Eval_${REPO_NAME}.md"
echo "Writing evaluation to: $OUTPUT"
```

---

## Assets & Reference Files

**Scripts — run before scoring:**
- `scripts/check_tdd.py` — completeness + Priority Score formula verification. Feeds D1, D3, D5.
- `scripts/spot_check_repo.py` — verifies 5 highest-stakes claims against repo. Feeds D2, D4, G3.

**Assets:**
- `assets/Document_Evaluation_Template.md` — concise evaluation report template with scorecard, gates, issues table, and conclusion.

**References:**
- `references/eval-dimension-mapping.md` — maps each dimension to TDD sections with **exact scoring thresholds and mandatory deduction rules**.

---

## Pre-Delivery Checklist

- [ ] All 8 dimension scores assigned with one-sentence evidence
- [ ] All mandatory deductions from eval-dimension-mapping.md applied exactly
- [ ] G3 checked before composite; G1/G2 checked after composite
- [ ] Composite score correct to 2 decimal places
- [ ] Result band matches composite (PASS ≥ 7.50, BORDERLINE 5.00–7.49, FAIL < 5.00)
- [ ] G4 and G5 checked after composite alongside G1/G2
- [ ] Exactly 3 strengths, each one sentence with evidence
- [ ] Issues table has 1–5 rows ranked CRITICAL → MAJOR → MINOR
- [ ] Conclusion is 2–3 sentences covering: what's right, what's wrong, fitness for DD generator
- [ ] No `{{placeholder}}` text remains in the output file
- [ ] Placeholder Reference section removed

---

## Appendix — Dimension Scoring Rubric

### D1 — Input Coverage (20%)

Did the TDD extract all relevant information from the repository?

| Ceiling | Condition |
|---------|-----------|
| 10 | 0 missing dimensions, 0 generic phrases, ≥ 25 file:line refs |
| 9 | 0 missing dimensions, ≤ 1 generic phrase, ≥ 20 file:line refs |
| 7 | ≤ 2 missing dims, ≤ 3 generic phrases, ≥ 10 file:line refs |
| 5 | ≤ 4 missing dims, ≤ 6 generic phrases |
| 3 | ≤ 8 missing dims |
| 1 | > 8 missing dims |

### D2 — Translation Accuracy (20%)

Are the TDD's factual claims correct?

| Ceiling | Condition |
|---------|-----------|
| 10 | 0 `incorrect`, 0 `unverifiable` verdicts |
| 9 | 0 `incorrect`, ≤ 1 `unverifiable` |
| 6.5 cap | 1 `incorrect` verdict |
| 4.5 cap | 2 `incorrect` verdicts |
| 2.5 cap | ≥ 3 `incorrect` verdicts |

### D3 — Template Adherence (15%)

Is every section present and all placeholders filled?

| Ceiling | Condition |
|---------|-----------|
| 10 | 0 placeholders, 0 missing sections/dimensions, all 3 horizons |
| 9 | 0 placeholders, 0 missing sections/dimensions |
| 7 | 3–5 placeholders, 0 missing sections/dimensions |
| 5 | 6–10 placeholders OR 1 missing dimension |
| 3 | 11–20 placeholders OR 2–4 missing dimensions |
| 1 | > 20 placeholders OR ≥ 5 missing dimensions |

### D4 — Source Traceability (12%)

Can claims be traced to specific files? **Gate G4: D4 < 4.0 caps composite at 5.50.**

| Ceiling | Condition |
|---------|-----------|
| 10 | ≥ 30 file:line refs, all spot-checked refs confirmed |
| 9 | ≥ 25 refs, all confirmed |
| 7 | 15–24 refs, ≤ 1 unverifiable |
| 5 | 8–14 refs |
| 3 | 3–7 refs |
| 1 | < 3 refs |

### D5 — Synthesis Quality (12%)

Are sections internally consistent? **Gate G5: D5 < 4.0 caps composite at 5.50.**

| Ceiling | Condition |
|---------|-----------|
| 10 | 0 violations, causal dependency chain |
| 9 | 0 violations |
| 7 | 1 violation |
| 5 | 2–3 violations |
| 3 | 4–6 violations |
| 1 | 7+ violations OR contradicting sections |

### D6 — Clarity & Readability (10%)

Are findings clear and unambiguous? (Sample 8 findings, not 5.)

| Ceiling | Condition |
|---------|-----------|
| 10 | 8/8 sampled findings have What+Why+Where |
| 9 | 7/8 |
| 7 | 6/8 |
| 5 | 4/8 |
| 3 | 3/8 |
| 1 | ≤ 2/8 |

### D7 — Insight & Value Add (7%)

Does the TDD surface non-obvious findings?

| Ceiling | Condition |
|---------|-----------|
| 10 | ≥ 4 non-obvious insights + causal chain |
| 9 | ≥ 3 non-obvious insights with repo-specific evidence |
| 7 | 2 genuine insights; repo-specific recommendations |
| 4 | Accurate but mechanical; generic recommendations |
| 2 | Purely mechanical extraction |
| 1 | No analytical contribution |

### D8 — Actionability (4%)

Can an engineer act on Horizon 1 immediately?

| Ceiling | Condition |
|---------|-----------|
| 10 | 100% of H1 items have all 5 parts (verb, file, DoD, effort, prereq) |
| 8 | ≥ 80% have all 5 |
| 6 | 60–79% |
| 4 | 40–59% |
| 2 | 20–39% |
| 1 | < 20% |
