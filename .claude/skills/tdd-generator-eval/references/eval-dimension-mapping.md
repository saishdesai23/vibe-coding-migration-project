# Eval Dimension → TDD Section Mapping

For each of the 8 evaluation dimensions, this file lists the TDD sections to inspect, the exact scoring thresholds, and mandatory deduction rules. All thresholds are **hard ceilings** — the evaluator must apply them mechanically. No dimension score may exceed its ceiling. No deduction may be waived or reduced.

> **Scoring principle:** Start at the ceiling set by the threshold table. Apply every applicable deduction. The result is the dimension score. Floor is **0.0** (not 1.0). Round to one decimal place.

---

## D1 — Input Coverage (20%)

**What it measures:** Did the TDD extract all relevant information from the repository?

**TDD sections to inspect:**
- §2.1 Solution Structure — module table must list every top-level project with LOC and file counts
- §2.4 Package Inventory — all dependencies listed, not just the first few
- §2.7 Test Projects — must name the actual test framework, not just "tests present"
- §3 D1–D17 Evidence sections — each must have repo-specific bullet points, not template prose
- §7B File Inventory — all user-authored files listed with LOC and responsibility
- §7A Raw Metrics — all 13 numeric fields populated with non-zero values

**Scoring thresholds (from check_tdd.py):**

| Condition | Ceiling |
|-----------|---------|
| 0 missing dimensions, 0 generic phrases, ≥ 25 file:line refs | 10 |
| 0 missing dimensions, ≤ 1 generic phrase, ≥ 20 file:line refs | 9 |
| ≤ 1 missing dimension, ≤ 2 generic phrases, ≥ 15 file:line refs | 8 |
| ≤ 2 missing dimensions, ≤ 3 generic phrases, ≥ 10 file:line refs | 7 |
| ≤ 4 missing dimensions, ≤ 6 generic phrases | 5 |
| ≤ 8 missing dimensions | 3 |
| > 8 missing dimensions | 1 |

**Mandatory deductions (cumulative, applied after ceiling):**
- Each missing dimension (D1–D17): **−1.0 pt**
- Each generic template phrase still present (from `GENERIC_SIGNALS`): **−0.5 pt**
- §7B with < 5 entries for a repo with > 20 source files: **−1.0 pt**
- §7A with ≥ 3 zero or blank numeric fields: **−1.0 pt**
- D11 or D12 with no repo-specific evidence when the repo has detectable content: **−0.5 pt** each
- §2.4 lists fewer than 50% of actual dependencies (from spot-check): **−1.0 pt**
- Any dimension section with ≤ 2 evidence bullets: **−0.5 pt** per such dimension (max −3.0)

---

## D2 — Translation Accuracy (20%)

**What it measures:** Are the TDD's factual claims about the codebase correct?

**Claims to verify (from spot_check_repo.py):**
- Runtime version (§2.2, D1) → check manifest files
- Package versions (§2.4) → check lock files
- LOC counts (§2.1, §2.3, §7A) → `wc -l` on a sample
- Test file count and framework (§2.7, D6) → find test files
- CI/CD pipeline existence (D10, §7E) → check for workflow files
- LOC per file claims (§2.3) → verify top-3 largest files
- Any `file:line` reference → open the file and confirm
- Priority Score calculations → verify formula: `(Severity×2) + Blast Radius + Frequency`

**Scoring thresholds (from spot_check_repo.py summary):**

| spot-check `incorrect` count | Ceiling |
|------------------------------|---------|
| 0 incorrect, 0 unverifiable | 10 |
| 0 incorrect, ≤ 1 unverifiable | 9 |
| 1 incorrect | 6.5 (hard cap) |
| 2 incorrect | 4.5 (hard cap) |
| ≥ 3 incorrect | 2.5 (hard cap) |

**Mandatory deductions (cumulative, applied after ceiling):**
- Each `incorrect` verdict from spot-check: **−2.0 pt exactly**
- Each `unverifiable` verdict: **−0.5 pt**
- Each Priority Score formula error (from check_tdd.py): **−0.5 pt**
- LOC that is implausibly round (exactly 10,000) or off by > 50%: **−1.5 pt**
- `file:line` reference pointing to a non-existent file: **−1.5 pt per occurrence** (max −4.5)
- **Gate G3**: Any `incorrect` verdict on a claim the TDD stated with high confidence (e.g. "the runtime is X", "there are N test files") → D2 capped at 5.5

---

## D3 — Template Adherence (15%)

**What it measures:** Is every section of TDD_Template.md correctly and fully populated?

**Full section checklist:**
```
Header: System Name · Repository · Date · Analyst · Report Version  (5 fields)
§1: Executive Summary (overview para + 5 bullets + posture sentence)
§2.1–§2.8: All 8 repository overview sub-sections
§3 D1–D17: All 17 dimension blocks (Summary + Evidence + 4-metric scoring table)
§4: Master Scoring Matrix (17 rows) + Score Distribution (4 band rows)
§5: Top 10 Findings (10 rows fully populated, all 6 columns)
§6: Horizon 1 + Horizon 2 + Horizon 3 (each with table + sequencing rationale)
§7A–§7E: All 5 appendix sections
```

**Scoring thresholds (from check_tdd.py):**

| Condition | Ceiling |
|-----------|---------|
| 0 unfilled placeholders, 0 missing sections, 0 missing dimensions, all 3 horizons | 10 |
| 0 unfilled placeholders, 0 missing sections, 0 missing dimensions | 9 |
| 1–2 unfilled placeholders, 0 missing sections, 0 missing dimensions | 8 |
| 3–5 unfilled placeholders, 0 missing sections/dimensions | 7 |
| 6–10 unfilled placeholders OR 1 missing dimension | 5 |
| 11–20 unfilled placeholders OR 2–4 missing dimensions | 3 |
| > 20 unfilled placeholders OR ≥ 5 missing dimensions | 1 |

**Mandatory deductions (cumulative, applied after ceiling):**
- Each unfilled placeholder: **−0.4 pt** (raised from 0.3)
- Each missing top-level section (§1–§7): **−2.0 pt**
- Each missing dimension (D1–D17): **−0.5 pt**
- §5 Top 10 table with < 10 rows: **−0.5 pt per missing row** (no cap)
- §4 Matrix with < 17 rows: **−0.5 pt per missing row** (no cap)
- §6 missing any horizon: **−1.5 pt per missing horizon**
- Scoring table columns removed or renamed: **−1.5 pt**
- Header field blank or still template text: **−0.3 pt per field**

---

## D4 — Source Traceability (12%)

**What it measures:** Can every finding be located in a real file?

**Expected format:**
- `file/path/to/file.py:42` — specific line (strongest)
- `file/path/to/file.py` — whole-file finding (acceptable)
- Pattern-level: `grep result: "SELECT.*+" in 3 files` — acceptable only when instances are numerous and files are named

**Sections where traceability is most critical:**
- D7 Injection-Vulnerable SQL — must have `file:line` for every instance
- D9 Security — hardcoded secrets and injection must have `file:line`
- D3 Code Quality — dead code, long functions must name the file
- D13 Config & Secrets — duplicated values must name both files
- §2.3 Large Files table — file paths and LOC required

**Scoring thresholds:**

| file:line reference count (from check_tdd.py `d1_signals.file_line_references`) | Ceiling |
|---|---|
| ≥ 30 references, all spot-checked refs confirmed | 10 |
| ≥ 25 references, all spot-checked refs confirmed | 9 |
| 20–24 references, ≤ 1 unverifiable | 8 |
| 15–19 references, ≤ 1 unverifiable | 7 |
| 8–14 references | 5 |
| 3–7 references | 3 |
| < 3 references | 1 |

**Mandatory deductions (cumulative, applied after ceiling):**
- Each `unverifiable` spot-check verdict on a claim with no citation: **−1.0 pt**
- Each `incorrect` spot-check on a file:line ref (file missing or content mismatch): **−1.5 pt**
- D7 or D9 findings that assert vulnerabilities without any `file:line`: **−2.0 pt**
- §2.3 Large Files table missing file paths: **−0.5 pt**
- Any dimension (D1–D17) with zero file references and a non-trivial finding: **−0.5 pt** (max −3.0)

**Acceptable gaps (do not penalise):**
- D11 Concurrency absence (no concurrent code = nothing to cite)
- D14 Observability absence (no APM = nothing to cite)
- Dimensions that explicitly state "not applicable" with justification

---

## D5 — Synthesis Quality (12%)

**What it measures:** Are the TDD's sections internally consistent and mutually reinforcing?

**Cross-section consistency checks (all mandatory):**

1. **Executive Summary vs §4 Matrix** — The 5 critical findings in §1 must match the 5 highest Priority-Score dimensions in §4. Mismatch = −1.0 pt per misplaced item (no cap).

2. **Priority Score formula** — `Priority Score = (Severity × 2) + Blast Radius + Frequency of Change`. Each mismatch = −0.5 pt. (These are counted in D2 for accuracy, **and separately here** for synthesis — double jeopardy is intentional.)

3. **§5 Top 10 ordering** — Ranked by Priority Score descending; D9 Security findings with score ≥ 12 must appear before non-security findings of equal score. Misordering = −0.5 pt per misplaced row (no cap).

4. **§6 Roadmap horizon placement:**
   - H1: Critical/High findings with Effort S or M, no architectural changes
   - H2: Structural refactors building on H1
   - H3: Strategic / XL-effort items
   - Misclassified item = −1.0 pt each (no cap)

5. **Key Dependency Chain** — Must be a causal sequence where each item's completion enables the next. A random list with no dependency logic = −2.0 pt. A list that merely re-orders §5 by score = −1.5 pt.

6. **§4 Score Distribution** — Band counts (Critical/High/Medium/Low) must match the actual severity counts across D1–D17. Mismatch = −0.5 pt per incorrect band count.

**Scoring thresholds:**

| Total violations (formula errors + consistency violations) | Ceiling |
|---|---|
| 0 violations, causal dependency chain | 10 |
| 0 violations | 9 |
| 1 violation | 7 |
| 2–3 violations | 5 |
| 4–6 violations | 3 |
| 7+ violations OR sections contradict each other | 1 |

---

## D6 — Clarity & Readability (10%)

**What it measures:** Can an engineer read a dimension section and immediately understand what to do?

**A well-written finding has three parts:**
1. **What** — the specific problem (not a category, an instance)
2. **Why** — the risk or consequence (business impact, not just "bad practice")
3. **Where** — the file, line, or module (not "in the codebase")

**Scoring method:** Sample 8 findings: 2 from D9 (Security), 2 from D7 (Data Access), 2 from §5 Top 10, 2 from any other dimension. Count how many have all three parts.

| Findings with all 3 parts (out of 8 sampled) | Ceiling |
|-----------------------------------------------|---------|
| 8/8 | 10 |
| 7/8 | 9 |
| 6/8 | 7 |
| 5/8 | 6 |
| 4/8 | 5 |
| 3/8 | 3 |
| ≤ 2/8 | 1 |

**Mandatory deductions (cumulative, applied after ceiling):**
- Each instance of "several places", "some files", "various modules" without naming them: **−0.5 pt** (no cap)
- Each instance of "could be improved", "should be considered" without stating what and where: **−0.5 pt** (raised from 0.3)
- Padding sentences (describe what TDD looked for, not what it found): **−0.5 pt each** (max −2.0)
- Executive Summary bullets that repeat dimension name without stating risk: **−0.5 pt each** (no cap)
- Dimension summary that is a single sentence with no specifics: **−0.5 pt per dimension** (max −3.0)

---

## D7 — Insight & Value Add (7%)

**What it measures:** Does the TDD contain observations the repo author would not find easily on their own?

**High-value insight examples (must be present to score 7+):**
- Cascade risks: "D2 lack of interfaces makes D6 testing structurally impossible"
- Hidden dependencies: "`config.py` imported by 12 of 15 files = highest blast-radius fix"
- Aggregate risk quantification: "7 of 17 dimensions score High/Critical, concentrated in data + security"
- Systemic root cause: "All 3 Critical findings share root cause: no separation of concerns"

**Low-value mechanical output (penalise):**
- Dimension summaries that just list grep output
- Generic recommendations: "add unit tests", "update dependencies" with no context
- Key Dependency Chain that is just top 5 findings in score order
- Evidence that restates the dimension definition without repo-specific data

**Scoring thresholds:**

| Condition | Ceiling |
|-----------|---------|
| ≥ 4 non-obvious insights with repo-specific evidence + causal chain | 10 |
| ≥ 3 non-obvious insights with repo-specific evidence | 9 |
| 2 genuine insights; recommendations are repo-specific | 7 |
| 1 genuine insight; some repo-specific recommendations | 6 |
| Findings accurate but mechanical; recommendations generic | 4 |
| Purely mechanical extraction; no analytical value | 2 |
| No analytical contribution | 1 |

**Mandatory deductions (cumulative, applied after ceiling):**
- Each generic recommendation with no repo-specific context: **−0.5 pt** (no cap — raised from max −2.0)
- Key Dependency Chain is just a sorted list: **−1.5 pt** (raised from −1.0)
- Each dimension evidence section that merely restates grep counts with no interpretation: **−0.3 pt** (max −2.0)

---

## D8 — Actionability (4%)

**What it measures:** Can an engineer start Horizon 1 Item 1 on Monday morning with only the TDD?

**A fully actionable Horizon 1 item has all 5:**
1. Verb-led action ("Replace", "Remove", "Migrate", "Add", "Extract")
2. Named file or module where work starts
3. Clear definition of done
4. Effort estimate (S/M/L/XL)
5. Stated prerequisite (or "None")

**Scoring method:** Check all Horizon 1 items. Count how many have all 5 parts.

| H1 items with all 5 parts | Ceiling |
|----------------------------|---------|
| 100% of H1 items | 10 |
| ≥ 80% of H1 items | 8 |
| 60–79% of H1 items | 6 |
| 40–59% of H1 items | 4 |
| 20–39% of H1 items | 2 |
| < 20% of H1 items | 1 |

**Mandatory deductions (cumulative, applied after ceiling):**
- §5 Top 10 Recommended Action column contains category labels instead of concrete sentences: **−1.5 pt** (raised from −1.0)
- §5 Business Risk column restates the finding instead of naming a consequence: **−0.5 pt per row** (max −2.5)
- Any H1 item like "Improve error handling across the codebase" (no file, no verb, no scope): **−1.5 pt each** (raised from −1.0, no cap)
- §6 Horizon 1 has no sequencing rationale paragraph: **−1.0 pt**
