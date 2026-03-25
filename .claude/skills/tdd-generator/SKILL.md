---
name: tdd-generator
description: "Populate a Technical Debt Document (TDD) by reading a code repository and filling every section of a TDD_Template.md. Use this skill whenever the user wants to generate, produce, populate, or fill a technical debt document or TDD from source code — regardless of programming language or framework. Trigger on phrases like 'generate a TDD', 'fill the technical debt doc from the repo', 'document the technical debt', 'populate the TDD template', 'create a technical debt document from this codebase', or any request that involves producing structured technical debt documentation by analysing source code. Also trigger when the user provides or references both a TDD template file and a code repository together."
---

# TDD Generator

Generates a populated Technical Debt Document (TDD) by systematically reading a code repository and filling in every section of a `TDD_Template.md`. Works across any language or framework.

## Autonomous Execution Policy

**This skill runs end-to-end without pausing for human confirmation.** Do not ask the user to confirm, approve, or choose at any point during execution. Every decision has a default resolution below — use it and move on. The only acceptable reason to stop is if the current working directory contains zero source files.

| Situation | Auto-Resolution |
|---|---|
| Template not found at user path | Fall through to next resolution step silently |
| Multiple templates found | Use the one in the current working directory; if none, use bundled |
| REDD exists but looks incomplete | Use whatever is there; do not wait for a complete version |
| Ambiguous primary language | Use the language with the most source files by count |
| Cannot determine runtime version | Write "Not declared in any manifest file" in §2.2 and score D1 accordingly |
| Eval scripts not found | Fall back to grep-based check silently — do not ask where they are |
| CVE audit tools unavailable | Document the limitation in D5 and continue |
| A dimension has no findings | Write "No issues identified in the current codebase." — do not ask if the user wants deeper analysis |
| File is unreadable (binary/encoding) | Log it in §7C (Inaccessible Files) and continue |
| Repository is very large (>500 files) | Apply sampling strategy automatically — do not ask permission |

## Directory Layout

```
<working-directory>/          ← source repo (current directory when skill runs)
├── ... source code ...
└── TDD_<RepoName>.md         ← output written here

.claude/
└── skills/tdd-generator/     ← this skill
    ├── SKILL.md
    ├── assets/TDD_Template.md
    └── references/tdd-section-extraction-guide.md
```

**Source repo:** the current working directory (`pwd`)
**Output:** `./TDD_<RepoName>.md` in the current working directory

## Inputs

| Input | Description |
|---|---|
| `TDD_Template.md` | Bundled at `assets/TDD_Template.md`. Use the user's own version if provided, or one found in the current directory; otherwise fall back to the bundled asset. |
| Source repository | The current working directory — the codebase to analyse. |

## Output

| Output | Description |
|---|---|
| `TDD_<RepoName>.md` | Populated template saved to the root of the current working directory. |

## Assets & Reference Files

| File | Purpose |
|---|---|
| `assets/TDD_Template.md` | Canonical template: 17 dimensions, scoring matrix, Top 10 Findings, three-horizon roadmap, appendix. Use unless the user supplies their own. |
| `references/tdd-section-extraction-guide.md` | Section-by-section extraction guide. Contains bash commands, scoring guidance, and what to look for when filling each of the 33 template sections. Read the relevant sub-section before filling each part of the output. |

## Step-by-Step Process

### Step 1 — Locate and Read the Template

Resolve the template automatically using this deterministic fallback chain — no `find` needed, no user prompt:

1. **User-provided path** — if the user's original message included an explicit template path, use it.
2. **`./TDD_Template.md`** — check the current working directory.
3. **`assets/TDD_Template.md`** — bundled default (always exists, relative to this skill file).

If step 1 path doesn't exist, silently fall through to step 2. If step 2 doesn't exist, silently fall through to step 3. Never ask the user which template to use.

The bundled template covers **17 assessment dimensions** (D1–D17), a Master Scoring Matrix, Top 10 Findings table, a three-horizon Remediation Roadmap, and a detailed Appendix. Read it in full before doing anything else.

Map every section heading and placeholder in the template into a checklist — do not skip any section, even if you find no issues (write "None identified" in that case).

**Template section map (bundled version):**

| Section | Contents |
|---|---|
| Header | System Name, Repository, Date, Analyst, Version |
| §1 | Executive Summary: system overview + 5 critical findings + overall posture |
| §2 | Repository Overview: Solution Structure, Target Runtime, Large Files, Package Inventory, Database Access, Config Files, Test Projects, Code Quality Tooling |
| §3 | Dimension Assessments D1–D17: Summary, Evidence bullets, 4-metric scoring table each |
| §4 | Master Scoring Matrix + Score Distribution |
| §5 | Top 10 Findings table |
| §6 | Remediation Roadmap: Horizon 1 (0–3 mo), Horizon 2 (3–12 mo), Horizon 3 (12+ mo) |
| §7 | Appendix: Raw Metrics, File Inventory, Inaccessible Files, Database Schema, CI/CD Pipeline Inventory |

### Step 2 — Survey the Repository Structure

Get a high-level map of the current directory before diving into files:

```bash
ls -la

find . -type f \( -name "*.md" -o -name "*.json" -o -name "*.toml" \
  -o -name "*.yaml" -o -name "*.yml" -o -name "*.lock" \
  -o -name "*.txt" -o -name "Makefile" -o -name "Dockerfile" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" ! -path "*/vendor/*" \
  ! -path "*/__pycache__/*" ! -path "*/dist/*" ! -path "*/build/*" \
  ! -path "*/.next/*" | head -60

find . -type f ! -path "*/.git/*" ! -path "*/node_modules/*" \
  ! -path "*/vendor/*" ! -path "*/dist/*" ! -path "*/build/*" \
  ! -path "*/__pycache__/*" ! -path "*/.next/*" \
  | sed 's/.*\.//' | sort | uniq -c | sort -rn | head -20
```

Use this survey to identify the primary language(s), dependency files (`package.json`, `requirements.txt`, `go.mod`, `pom.xml`, `Cargo.toml`, etc.), config files, CI/CD pipelines, Dockerfiles, and test directories.

**REDD cross-referencing:** If `REDD_<RepoName>.md` exists in the working directory (generated by Phase 1), read it and use its architectural findings to seed D2 (Architecture), D7 (Data Access), D12 (Integration), and D15 (Data Integrity) evidence. Cross-reference rather than re-derive — this avoids duplicate analysis and improves accuracy.

### Step 3 — Bulk Evidence Collection

Before analysing individual dimensions, run **all** grep/find commands once and cache results. This eliminates redundant scans across dimensions that search for the same patterns.

Consult `references/tdd-section-extraction-guide.md` → **§ Bulk Evidence Collection** for the full command set. The bulk scan covers:

| Evidence Cache | Used By | Commands |
|---|---|---|
| File inventory + LOC | §2.1, §2.3, §7B, D2, D3 | `find` + `wc -l` |
| Runtime version | §2.2, D1 | Version file reads |
| Dependencies + lock files | §2.4, D5, §7A | Manifest reads |
| Database patterns | §2.5, D7, D9, D15 | DB driver/ORM/injection grep |
| Config files | §2.6, D13 | Config file find |
| Test files + frameworks | §2.7, D6, §7A | Test file find + framework grep |
| Code quality tooling | §2.8, D17 | Linter/formatter find |
| CI/CD pipelines | D10, §7E | Pipeline file find |
| TODO/FIXME/HACK | D3, D16 | Comment grep |
| Error handling patterns | D8 | Catch/except grep + logger grep |
| Security patterns | D9, D13 | Credential/injection/crypto grep |
| External API calls | D12 | HTTP client grep |
| Concurrency patterns | D11 | Thread/async/lock grep |
| Observability | D14 | APM/health grep |
| Data patterns | D15 | Model/migration/delete grep |

**All downstream steps reference these cached results instead of re-running commands.**

### Step 4 — Deep Code Analysis

Read source files strategically, focusing on signal-rich locations.

**Priority reading targets:** entry points (`main.*`, `index.*`, `app.*`, `server.*`), core business logic modules, database/ORM models and migrations, API layer (routes, controllers, handlers), configuration and environment handling, test files, and CI/CD pipeline definitions.

**For each file, look for:** code smells (long functions, deep nesting, magic numbers, copy-paste), missing or inadequate error handling, security anti-patterns (hardcoded secrets, unvalidated input, SQL string concatenation), outdated dependencies, missing tests, TODOs/FIXMEs/HACKs, tight coupling, god classes, performance concerns (N+1 queries, missing indexes, unbounded loops), and documentation gaps.

**Context-aware verification rule:** Any finding scored Severity ≥ 4 must be verified by reading 3–5 lines of surrounding context from the actual file — grep output alone is not sufficient. This prevents false positives from comments, test fixtures, documentation, and variable names.

If the repository is large (>200 source files), read the sampling strategy first: `references/tdd-section-extraction-guide.md` → §2.1 and each dimension section.

### Step 5 — Parallel Dimension Assessment

Categorise every finding using the structured findings ledger, then fill template sections using parallel waves.

#### Findings Ledger

Before filling the template, build a structured **findings ledger** — a markdown table where each row is one finding:

```markdown
| # | Dimension | File | Line | Description | Severity | Effort | Frequency | Blast Radius | Priority Score |
|---|-----------|------|------|-------------|----------|--------|-----------|--------------|----------------|
| 1 | D9 | auth.py | 42 | SQL injection via string concat | 5 | 2 | 3 | 5 | 18 |
| 2 | D1 | .nvmrc | 1 | Node 16 is EOL since Sep 2023 | 4 | 2 | 2 | 5 | 15 |
```

**Priority Score formula:** `(Severity × 2) + Blast Radius + Frequency of Change` → range 4–20. Score ≥ 15 = Critical · 10–14 = High · 5–9 = Medium · < 5 = Low.

Populate this ledger from the bulk evidence cache + deep code analysis. Each finding gets exactly one row. Duplicate findings (same file:line across dimensions) are recorded once under the most relevant dimension.

The ledger becomes the **single source of truth** for all summary sections (§4, §5, §6).

#### Wave 0 — Repository Overview (§2)

Fill §2.1–§2.8 using the bulk evidence cache. This produces shared facts (LOC, dependency count, runtime version, test count) used by all dimension assessments.

#### Wave 1 — Independent Dimensions (parallel subagents)

Launch these **in parallel** as independent subagents. Each reads from the bulk evidence cache and source files, and produces its dimension output (Summary + Evidence + Scoring table). They do not depend on each other.

| Subagent | Dimensions | Rationale |
|---|---|---|
| Subagent A | D1, D5, D6, D10 | Runtime, dependencies, testing, CI/CD — each reads distinct files |
| Subagent B | D2, D3, D16, D17 | Architecture, code quality, docs, dev experience — structural analysis |
| Subagent C | D4, D8, D11, D14 | Performance, error handling, concurrency, observability — runtime patterns |

#### Wave 2 — Cross-referencing Dimensions (parallel subagents)

These dimensions cross-reference Wave 0 and Wave 1 outputs. Launch after Wave 1 merges.

| Subagent | Dimensions | Dependencies |
|---|---|---|
| Subagent D | D7, D9 | Cross-ref §2.5 DB patterns, D8 error handling for security context |
| Subagent E | D12, D13, D15 | Cross-ref D7 data access, §2.6 config files, D9 credential findings |

#### Wave 3 — Synthesis (sequential, in parent)

After all dimensions are complete, fill the summary sections in this order:

1. **§4 Master Scoring Matrix** — copy scores from each dimension's scoring table, compute Priority Scores from the findings ledger.
2. **§5 Top 10 Findings** — pull the 10 highest Priority Score items from the findings ledger.
3. **§6 Remediation Roadmap** — assign findings to horizons based on Priority Score and Effort.
4. **§1 Executive Summary** — write last, drawing from §4 and §5.
5. **§7 Appendix** — compile raw metrics, file inventory, schema, pipeline inventory.

### Step 6 — Cross-Section Consistency Validation

Before writing the output file, verify internal consistency:

| Rule | Check |
|---|---|
| §2.4 dep count = §7A dep count | Dependency count in Package Inventory matches Raw Metrics |
| §5 Top 10 sorted by Priority Score | Each row's score ≥ the next row's score (with D9 security tiebreak) |
| §1 "5 critical findings" = top 5 of §5 | Executive Summary bullets match first 5 of Top 10 Findings |
| §6 H1 items all have Priority ≥ 12, Effort ≤ M | Verify against §4 matrix |
| §6 H2 items have Priority 10–14 | Verify against §4 matrix |
| §4 Score Distribution sums to 17 | Critical + High + Medium + Low counts = 17 |
| §7A metrics match §2/§3 evidence | Total source files, test projects, injection locations, catch blocks all consistent |
| Priority Score formula | For each D1–D17: `(Severity × 2) + Blast Radius + Frequency = stated Priority Score` |

Fix any inconsistencies before proceeding.

### Step 7 — Self-Verification with Eval Scripts

Run the evaluation scripts from `tdd-generator-eval` against the draft output. Resolve the script path relative to this skill's directory (sibling skill folder) — do not search the filesystem:

```bash
REPO_NAME=$(basename "$(pwd)")
OUTPUT="./TDD_${REPO_NAME}.md"

# Resolve eval scripts relative to this skill's location (sibling folder)
SKILL_DIR="$(dirname "$(readlink -f "${BASH_SOURCE[0]:-$0}")" 2>/dev/null || echo ".claude/skills/tdd-generator")"
EVAL_SCRIPTS="${SKILL_DIR}/../tdd-generator-eval/scripts"

# 1. Mechanical completeness check
python3 "$EVAL_SCRIPTS/check_tdd.py" "$OUTPUT" 2>/dev/null

# 2. Spot-check 5 highest-stakes claims against actual repo
python3 "$EVAL_SCRIPTS/spot_check_repo.py" "$OUTPUT" "$(pwd)" 2>/dev/null
```

**Auto-fix results — do not ask the user:**
- **check_tdd.py:** If `placeholders.count > 0` → fill remaining placeholders automatically. If `scoring_tables[].formula_ok == false` → recalculate and fix the Priority Score. If any dimension/section is missing → add it with content derived from the bulk evidence cache.
- **spot_check_repo.py:** If any check has `verdict: "incorrect"` → re-read the relevant source file, correct the TDD claim silently, and continue. Do not ask the user whether to fix it.

If eval scripts are not found (sibling folder missing), silently fall back to the grep-based check — do not ask the user for the path:

```bash
for D in D1 D2 D3 D4 D5 D6 D7 D8 D9 D10 D11 D12 D13 D14 D15 D16 D17; do
  grep -q "### ${D}:" "$OUTPUT" && echo "✓ $D" || echo "✗ MISSING: $D"
done

for S in "Executive Summary" "Repository Overview" "Master Scoring Matrix" \
         "Top 10 Findings" "Remediation Roadmap" "Appendix"; do
  grep -q "$S" "$OUTPUT" && echo "✓ $S" || echo "✗ MISSING: $S"
done
echo "Section check complete."
```

If any sections are missing after the grep check, add them automatically before writing the final output.

### Step 8 — Write the Output File

Save the populated document to the root of the current working directory:

```
./TDD_<RepoName>.md
```

```bash
REPO_NAME=$(basename "$(pwd)")
OUTPUT="./TDD_${REPO_NAME}.md"
echo "Writing to: $OUTPUT"
```

All self-verification issues from Steps 6–7 must already be fixed before reaching this step. Write the file and proceed immediately to Step 9.

### Step 9 — CVE Scan

Attempt to run available package audit tools to enhance D5 (Dependency Management) with actual CVE data. Run all commands silently — if a tool is not installed, it fails quietly and the next one is tried:

```bash
# Try each tool — use whichever is available
npm audit --json 2>/dev/null | head -50
pip-audit --format json 2>/dev/null | head -50
govulncheck ./... 2>/dev/null | head -50
dotnet list package --vulnerable 2>/dev/null | head -50
bundle audit check 2>/dev/null | head -50
cargo audit 2>/dev/null | head -50
```

If any tool succeeds, incorporate its findings into D5 evidence and update the Priority Score if CVEs are found. If no audit tools are available, document this limitation in D5: *"CVE verification was not possible from source analysis alone. Run `[tool]` to confirm."*

## Quality Checklist

Before declaring the document complete, verify:

- [ ] Every section from the template is present and filled
- [ ] All findings include severity ratings
- [ ] All findings include file/location references where applicable
- [ ] No section contains only generic filler — every claim is grounded in the actual code
- [ ] The executive summary / overview accurately reflects the findings below it
- [ ] Recommendations are actionable (not just "improve this")
- [ ] Cross-section consistency validated (Step 6 rules all pass)
- [ ] Self-verification scripts run without errors (Step 7)
- [ ] The output file is saved to `./TDD_<RepoName>.md` in the current working directory

## Language-Specific Tips

Quick notes per ecosystem. For detailed patterns, see `references/tdd-section-extraction-guide.md`.

| Language | Key debt signals to look for |
|---|---|
| Python | Missing type hints, bare `except`, mutable defaults, no virtual env pinning |
| JavaScript/TypeScript | `any` types, `var` usage, callback hell, missing `await`, unhandled promise rejections |
| Java | Raw types, checked exception swallowing, god classes, missing `@Override` |
| Go | Ignored errors (`_`), goroutine leaks, overly large interfaces |
| C# | Synchronous I/O in async context, missing `using` blocks, reflection abuse |
| Ruby | Missing frozen string literals, N+1 ActiveRecord, monkey-patching core classes |
| Rust | Excessive `unwrap()`/`expect()`, `unsafe` blocks without documentation |
