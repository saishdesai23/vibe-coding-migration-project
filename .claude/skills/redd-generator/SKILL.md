---
name: redd-generator
description: "Populate a REDD (Reverse-Engineered Design Document) by reading a code repository and filling every section of a REDD_Template.md. Use this skill whenever the user wants to generate, produce, populate, or fill a design document or REDD from source code — regardless of programming language or framework. Trigger on phrases like 'generate a REDD', 'fill the design doc from the repo', 'reverse engineer documentation', 'populate the REDD template', 'create a design document from this codebase', or any request that involves producing structured documentation by analysing source code. Also trigger when the user provides or references both a template file and a code repository together."
---

# REDD Generator

Produce a fully populated REDD (Reverse-Engineered Design Document) by systematically reading a code repository and filling every section of `REDD_Template.md`. Works for any programming language.

## Directory Layout

```
<working-directory>/          ← source repo (current directory when skill runs)
├── ... source code ...
└── REDD_<RepoName>.md        ← output written here

.claude/
└── skills/redd-generator/    ← this skill
    ├── SKILL.md
    ├── assets/REDD_Template.md
    └── references/redd-section-extraction-guide.md
```

**Source repo:** the current working directory (`pwd`)
**Output:** `./REDD_<RepoName>.md` in the current working directory

## Inputs

| Input | Description |
|---|---|
| `REDD_Template.md` | Bundled at `assets/REDD_Template.md`. Use the user's own version if provided, or one found in the current directory; otherwise fall back to the bundled asset. |
| Source repository | The current working directory — the codebase to analyse. |

If either input is missing, ask the user to provide it before proceeding.

## Output

| Output | Description |
|---|---|
| `REDD_<RepoName>.md` | Populated template saved to the root of the current working directory. |

## Reference Files

| File | Purpose |
|---|---|
| `references/redd-section-extraction-guide.md` | Read in full before beginning extraction. Maps every template section to the exact code patterns, file types, and judgement rules needed to populate it correctly for any language. |

## Step-by-Step Process

### Step 1 — Confirm Inputs

1. Locate `REDD_Template.md`. If not provided, check `assets/` for the bundled default template.
2. Confirm the current working directory contains the source repository.
3. Note today's date for the `Date of Assessment` field.

### Step 2 — Survey the Repository

Before reading any individual file, build a structural map:

```
find . -type f -not -path '*/.git/*' -not -path '*/node_modules/*' -not -path '*/vendor/*' -not -path '*/dist/*' -not -path '*/build/*' -not -path '*/__pycache__/*' -not -path '*/.next/*' | sort
```

From the file listing, identify the primary language(s), workspace/solution file, sub-projects, entry point candidates (`main.*`, `app.*`, `program.*`, `index.*`, `server.*`, `cmd/`), config and resource files (`.env`, `appsettings.json`, `Dockerfile`, CI/CD files), test directory (`tests/`, `test/`, `spec/`, `__tests__/`), and generated or vendored directories to skip (`node_modules/`, `vendor/`, `dist/`, `build/`, `__pycache__/`, `.git/`).

### Step 3 — Read the Template

Load `REDD_Template.md` and build a checklist of every section, table, block, and placeholder `[bracket]` that must be filled. This checklist drives the rest of the process — do not skip any section.

### Step 4 — Extract Section by Section

Consult the relevant section of `references/redd-section-extraction-guide.md` before extracting each layer.

**Rules that apply to every section:** extract only what is evidenced in the code; write `[Not found in codebase]` for missing sections; use canonical types (`Integer`, `Text`, `Decimal`, `Boolean`, `DateTime`, `Blob`, `Null`, `Enumeration`) — never source-language type names outside Section 2.4; all pseudocode in `PROCEDURE...BEGIN...END` format; all cross-references in `(→ Lx.Identifier)` notation; no framework names, protocol method names, or library names outside Section 1.4.

**After completing each layer**, run a mini quality check: no source-language syntax, canonical types only, all cross-references present. Fix immediately before moving on.

#### Wave 1 — Parallel Extraction (use subagents)

Launch these **in parallel** as independent subagents. Each reads the source code and produces its layer output. They do not depend on each other.

| Layer | What it extracts |
|---|---|
| INVENTORY | Workspace structure, source module tables, config files, summary counts |
| LAYER 1 | System Can overview, entry point, layer separation, dependencies, service connections, recommended architecture, portability flags |
| LAYER 2 | Persistent storage, entity catalogue (one block per entity), relationships, canonical type mapping, data quality risks |
| LAYER 3 | Business rule catalogue (one block per rule), state transitions, invariants, domain constants |
| LAYER 4 | Screen inventory, screen specifications (one block per screen), navigation graph |
| LAYER 5 | Operations summary, operation records (one block per operation) |

#### Reconciliation

Merge all Wave 1 outputs. Verify cross-references are consistent (e.g., entity names in L2 match references in L3 rules, operation IDs in L5 match screen references in L4). Fix any mismatches before proceeding.

#### Wave 2 — Dependent Extraction (sequential, in parent)

These layers cross-reference Wave 1 outputs heavily. Extract them in the parent context after merging.

| Layer | What it extracts | Depends on |
|---|---|---|
| LAYER 6 | Role definitions, access control matrix, authentication & session pseudocode, security risk register, sensitive data inventory | L2 entities, L5 operations |
| LAYER 7 | Unit test catalogue, E2E journey specifications, integration test map, edge case register | L3 rules, L4 screens, L5 operations |

### Step 5 — Fill Document Metadata

At the bottom of the document, populate the metadata table:

| Field | Value |
|---|---|
| Template version | Copy from template |
| Produced by | `Claude (redd-generator skill)` |
| Reviewed by | `[Pending human review]` |
| Sign-off date | `[Pending]` |
| Risk register reviewed by | `[Pending]` |
| Risk register sign-off date | `[Pending]` |

### Step 6 — Quality Gate Pass

Before writing the final output, run through the Quality Gates Checklist at the end of `REDD_Template.md` and verify every item. Fix any failures before proceeding.

Critical gates most likely to need a fix pass: remaining `[bracket]` placeholders → replace or mark `[Not found in codebase]`; source-language type names outside Section 2.4 → replace with canonical type; source-language syntax in pseudocode → rewrite in `PROCEDURE...BEGIN...END`; missing cross-references between layers → add `(→ Lx.Identifier)` links; all injection risks → confirmed flagged `[RISK: CRITICAL]` in SEC register.

### Step 7 — Write Output

Save the populated document to the root of the current working directory:

```
./REDD_<RepoName>.md
```

```bash
REPO_NAME=$(basename "$(pwd)")
OUTPUT="./REDD_${REPO_NAME}.md"
echo "Writing to: $OUTPUT"
```

Always write to the current working directory root. If the user provided an explicit output path, use that instead. Confirm the resolved output path to the user before writing.

## Output Quality Standard

The completed REDD must meet this bar: **a developer with no prior knowledge of the source language or codebase must be able to fully reimplement the system from the document alone.** If any layer falls short of this standard, extract further before writing the output.

## Language Quick-Reference

If the extraction guide does not cover a specific language or framework, apply this general pattern:

| What to Find | Where to Look |
|---|---|
| Workspace / manifest | Top-level config file with dependency list |
| Entry point | File named `main`, `app`, `index`, `server`, or `program` |
| Entities / data models | Classes/structs serialised to storage; schema definition files |
| Business rules | Validation functions, service methods, guard clauses in handlers |
| Screens / UI | Files rendering views, handling user events, or defining routes |
| Operations | Repository or DAO methods; any function that reads/writes persistent state |
| Config | Files with environment keys, connection strings, feature flags |
| Tests | Files in `tests/`, `spec/`, `__tests__/` or matching `*_test.*`, `*.spec.*` |
