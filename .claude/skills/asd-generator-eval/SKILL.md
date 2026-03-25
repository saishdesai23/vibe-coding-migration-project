---
name: asd-generator-eval
description: Evaluate the performance of the asd-generator skill. Use this skill whenever the user wants to test, benchmark, measure, or evaluate the quality of the ASD (Architecture Standards Document) generator. Triggers on phrases like "evaluate the asd-generator", "test the ASD skill", "benchmark ASD generation", "measure performance of the architecture doc generator", or "run evals for asd-generator".
---

# ASD Generator — Eval Skill

Evaluates the quality of ASD documents produced by the `asd-generator` skill using a **5-dimension scoring framework** that produces a weighted composite score (0–100) and a conclusion statement.

---

## Directory Layout

```
asd-generator-eval/
├── SKILL.md                        ← this file
└── evals/
    ├── evals.json                  ← test cases with dimension-specific criteria
    └── files/
        ├── Reference_Links_1.md    ← input for eval 1 (React)
        └── Reference_Links_2.md    ← input for eval 2 (Vue.js)
```

---

## Evaluation Inputs

Each eval requires:

| Input | Source |
|---|---|
| `Reference_Links_<N>.md` | `evals/files/` — provides the technology declaration and reference URLs |
| `ASD_Template.md` | `asd-generator/assets/ASD_Template.md` — the base template structure |
| `asd-section-extraction-guide.md` | `asd-generator/references/` — the section-by-section mapping guide |
| Generated `[Technology]-ASD.md` | Output of the asd-generator skill run |

---

## Scoring Framework — 5 Dimensions

Each dimension is scored **0–10** using the rubric below. The composite score is a **weighted sum scaled to 0–100**.

| # | Dimension | Weight | What It Measures |
|---|---|---|---|
| D1 | Technology Detection | 10% | Correct identification from first line of Reference_Links.md, announcement before any work, consistent use throughout |
| D2 | Structural Completeness | 20% | All 14 sections + Glossary + Appendix A present; no empty sections; no residual `[placeholder]` tokens |
| D3 | Content Fidelity | 30% | Content is grounded in fetched reference material; claims are traceable to specific URLs; fallback content is labelled as community convention |
| D4 | Technology Specificity | 25% | Sections reference actual primitives, APIs, libraries, and patterns of the detected technology — not generic boilerplate |
| D5 | Extraction Guide Compliance | 15% | Content per section matches what `asd-section-extraction-guide.md` prescribes: correct source URLs consulted, correct concepts extracted, correct fallbacks applied |

**Composite Score** = (D1 × 0.10 + D2 × 0.20 + D3 × 0.30 + D4 × 0.25 + D5 × 0.15) × 10

---

## Scoring Rubrics

### D1 — Technology Detection (0–10)

| Score | Criteria |
|---|---|
| 10 | Technology read from first line of Reference_Links.md; announced to user before fetching/writing; `[Technology]` used consistently in title, filename, all section headers |
| 7–9 | Correct detection and announcement but minor inconsistency (e.g., uses "ReactJS" in one place vs "React" elsewhere) |
| 4–6 | Technology detected correctly but not announced before work began, or inferred from URLs instead of first line |
| 1–3 | Technology partially detected or wrong framework identified |
| 0 | Technology not detected or completely wrong |

### D2 — Structural Completeness (0–10)

| Score | Criteria |
|---|---|
| 10 | All 14 sections + Glossary + Appendix A present; every section has substantive content (≥3 sentences or equivalent); zero `[placeholder]` tokens remaining |
| 7–9 | All sections present; 1–2 sections are thin (< 3 sentences) or 1–2 residual placeholders |
| 4–6 | 1–3 sections missing or 3+ sections are essentially empty stubs |
| 1–3 | Major structural gaps; multiple sections missing or template largely unfilled |
| 0 | Output does not resemble the ASD template structure |

### D3 — Content Fidelity (0–10)

Evaluate by sampling **Sections 1, 3, 4, 5, 7, 9, 10, 12** (the 8 sections most likely to have fetchable reference content):

| Score | Criteria |
|---|---|
| 10 | ≥6 of 8 sampled sections contain content clearly derived from fetched reference docs (cites specific APIs, quotes rules, references official patterns); fallback content explicitly labelled |
| 7–9 | 4–5 of 8 sampled sections grounded in reference material; some fallback content unlabelled |
| 4–6 | 2–3 of 8 sampled sections grounded; most content appears to be general knowledge rather than extracted from URLs |
| 1–3 | Content is almost entirely generic; no evidence of reference URL content being used |
| 0 | Content is fabricated or contradicts official documentation |

### D4 — Technology Specificity (0–10)

For each of the 14 sections, check whether it names **actual technology-specific** items (not generic terms). Score based on how many sections pass this check:

| Score | Criteria |
|---|---|
| 10 | ≥12 of 14 sections reference technology-specific primitives, tools, libraries, or conventions (e.g., `useState`, `useEffect`, `Vitest`, `React.lazy()` for React) |
| 7–9 | 9–11 sections are technology-specific |
| 4–6 | 5–8 sections are technology-specific; remaining sections use only generic language |
| 1–3 | 2–4 sections are technology-specific; document reads as mostly generic |
| 0 | No technology-specific content; document could apply to any framework |

### D5 — Extraction Guide Compliance (0–10)

Cross-reference the generated ASD against `asd-section-extraction-guide.md`. For each section, check:
- Were the **prescribed source URLs** consulted (per the guide's "Primary source" field)?
- Were the **correct concepts** extracted (per the guide's "What to extract" field)?
- Where official docs were sparse, was the **correct fallback** applied (per the guide's "Fallback" field)?

| Score | Criteria |
|---|---|
| 10 | ≥12 of 14 sections match extraction guide prescriptions (correct sources, correct concepts, correct fallbacks) |
| 7–9 | 9–11 sections comply; minor deviations in source selection or fallback labelling |
| 4–6 | 5–8 sections comply; several sections use wrong sources or miss prescribed concepts |
| 1–3 | 2–4 sections comply; extraction guide largely ignored |
| 0 | No evidence the extraction guide was followed |

---

## Composite Score Interpretation

| Range | Grade | Meaning |
|---|---|---|
| 90–100 | Excellent | Production-ready ASD; minor polish only |
| 75–89 | Good | Solid ASD; a few sections need deeper content or better sourcing |
| 60–74 | Adequate | Usable but significant gaps in fidelity or specificity |
| 40–59 | Poor | Structural or content issues undermine usefulness |
| 0–39 | Failing | ASD is not fit for purpose |

---

## Step-by-Step Eval Workflow

### Step 1 — Gather inputs

For each eval in `evals/evals.json`:

1. Read `evals/files/Reference_Links_<N>.md` — note the declared technology from line 1
2. Read `asd-generator/assets/ASD_Template.md` — note the expected structure
3. Read `asd-generator/references/asd-section-extraction-guide.md` — this is your grading rubric for D3 and D5

### Step 2 — Run the asd-generator skill

For each eval, spawn a subagent that:
- Has the asd-generator SKILL.md loaded
- Receives the eval prompt from `evals.json`
- Uses the corresponding `Reference_Links_<N>.md` as input
- Captures the generated `[Technology]-ASD.md` output and execution trace

### Step 3 — Score each dimension

For each generated ASD, apply the 5 rubrics above. For each dimension:
1. Assign a score (0–10)
2. Record **evidence** — the specific lines, sections, or trace observations that justify the score
3. Note any **deductions** — what was missing or wrong

### Step 4 — Compute composite score and conclusion

```
Composite = (D1 × 0.10 + D2 × 0.20 + D3 × 0.30 + D4 × 0.25 + D5 × 0.15) × 10
```

Write a **1–2 sentence conclusion** that states the grade, identifies the strongest dimension, and names the single biggest improvement opportunity.

### Step 5 — Write the eval report

Produce `ASD-Generator-Eval-Report.md` in the current working directory using the report structure below.

---

## Report Structure

```markdown
# ASD Generator — Eval Report

**Date:** YYYY-MM-DD
**Skill evaluated:** asd-generator
**Evals run:** [N]

---

## Summary

| Eval | Technology | D1 | D2 | D3 | D4 | D5 | Composite | Grade |
|---|---|---|---|---|---|---|---|---|
| 1 | [Tech] | X/10 | X/10 | X/10 | X/10 | X/10 | XX/100 | [Grade] |
| 2 | [Tech] | X/10 | X/10 | X/10 | X/10 | X/10 | XX/100 | [Grade] |
| 3 | [Tech] | X/10 | X/10 | X/10 | X/10 | X/10 | XX/100 | [Grade] |
| **Average** | | **X** | **X** | **X** | **X** | **X** | **XX/100** | **[Grade]** |

### Dimension Key
- **D1** Technology Detection (10%) — **D2** Structural Completeness (20%) — **D3** Content Fidelity (30%) — **D4** Technology Specificity (25%) — **D5** Extraction Guide Compliance (15%)

---

## Eval 1 — [Eval Name]

**Prompt:** [prompt text]
**Input:** Reference_Links_<N>.md (`# [Technology]`)
**Composite Score: XX/100 ([Grade])**

| Dimension | Score | Evidence | Deductions |
|---|---|---|---|
| D1 Technology Detection | X/10 | [evidence] | [deductions or "None"] |
| D2 Structural Completeness | X/10 | [evidence] | [deductions or "None"] |
| D3 Content Fidelity | X/10 | [evidence] | [deductions or "None"] |
| D4 Technology Specificity | X/10 | [evidence] | [deductions or "None"] |
| D5 Extraction Guide Compliance | X/10 | [evidence] | [deductions or "None"] |

**Conclusion:** [1–2 sentence verdict for this eval]

---

## Eval 2 — [Eval Name]
[Same structure as Eval 1]

---

## Eval 3 — [Eval Name]
[Same structure as Eval 1]

---

## Overall Conclusion

**Average Composite Score: XX/100 ([Grade])**

[2–3 sentences: state the overall grade, name the strongest and weakest dimensions across all evals, and identify the single highest-impact improvement the skill should make.]
```

---

## Dimensions Reference (Quick Lookup)

| # | Dimension | Weight | Key Question |
|---|---|---|---|
| D1 | Technology Detection | 10% | Was the technology read from line 1, announced, and used consistently? |
| D2 | Structural Completeness | 20% | Are all sections present with substantive content and no placeholders? |
| D3 | Content Fidelity | 30% | Is content traceable to fetched reference URLs, not just general knowledge? |
| D4 | Technology Specificity | 25% | Does each section name the technology's actual primitives and tools? |
| D5 | Extraction Guide Compliance | 15% | Does each section follow the extraction guide's prescribed sources, concepts, and fallbacks? |
