---
name: dd-generator
description: >
  Generate a fully populated Design Document (DD) ready for code generation,
  by synthesising four inputs: an Arch Standard Document (ASD), a
  Reverse-Engineered Design Document (REDD), a Technical Debt Document (TDD),
  and a source-code repository. Identifies the target technology language and
  stack from the ASD, then populates DD_Template.md section by section.
  Trigger on phrases like "generate a design document", "create a DD",
  "build the design doc from the REDD and ASD", "populate the DD template",
  "make this ready for code generation", or any request that combines an
  architecture standard with a REDD and source code to produce an
  implementation-ready design blueprint.
---

# Design Document (DD) Generator

Produce a fully populated, implementation-ready Design Document by
synthesising an Arch Standard Document (ASD), a Reverse-Engineered Design
Document (REDD), a Technical Debt Document (TDD), and a source-code
repository. The output drives the next step: **code generation**.

---

## Inputs

| # | Input File | Description |
|---|---|---|
| 1 | `[Technology]-ASD.md` | Arch Standard Document — defines the **target** technology, language, frameworks, folder structure, coding conventions, and quality gates. |
| 2 | `REDD_<RepoName>.md` | Reverse-Engineered Design Document — the language-agnostic blueprint of the **source** system (entities, business rules, screens, operations, security, tests). |
| 3 | `TDD_<RepoName>.md` | Technical Debt Document — catalogued risks, anti-patterns, and defects found in the source codebase that must be addressed in the target. |
| 4 | Source repository | The actual source-code directory — used to verify, supplement, and cross-check the REDD and TDD. |
| 5 | `DD_Template.md` | The Design Document template to populate (bundled with this skill). |

If any of inputs 1–4 are missing, ask the user to provide them before proceeding.

---

## Reference Files

Before starting, load both reference files:

- **`references/dd-section-extraction-guide.md`** — Per-section instructions mapping each DD template section to its source inputs, extraction rules, and target-language adaptation patterns.

---

## Step-by-Step Process

### Step 1 — Identify the Target Language & Stack

Read `[Technology]-ASD.md` in full. Extract and record:

| Field | Where to Find It |
|---|---|
| **Primary language** | Top-level language declaration or "Language Standards" section |
| **UI framework / runtime** | Framework selection table or "Tech Stack" section |
| **Key libraries** | Dependency tables, "Approved Packages" lists |
| **Folder / module conventions** | "Project Structure" or "Folder Standards" section |
| **Naming conventions** | "Naming Standards", "Code Style" sections |
| **Testing framework & coverage thresholds** | "Testing Standards" section |
| **Linting / formatting rules** | "Code Quality" or "CI/CD" section |
| **Security requirements** | "Security Standards" section |

Store these as the **Target Profile**. Every design decision in the DD must
align with this profile.

---

### Step 2 — Load and Survey All Inputs

1. **REDD** — Skim all layers (L1–L7). Note entity names, rule IDs (RULE-x),
   operation IDs (OP-xx), screen IDs (SCR-xx), and role definitions.
2. **TDD** — Note each debt item ID, severity, and the system area it affects.
3. **Source repo** — Run a quick file survey to verify the REDD is accurate
   and to catch anything the REDD may have missed:
   ```
   find <repo_path> -type f | sort
   ```
4. **DD_Template.md** — Build a checklist of every `[placeholder]`, table row,
   and code block that must be filled. This checklist drives the rest of the
   process.

---

### Step 3 — Populate the DD Section by Section

Work through `DD_Template.md` in order. For each section, consult
`references/dd-section-extraction-guide.md` for precise instructions.

The population sequence is:

1. **Document Header & Metadata** — project name, source→target description, version, date, status.
2. **Executive Summary** — migration/redesign scope tables drawn from REDD INVENTORY; technology stack decision table from ASD Target Profile; top risks table from TDD (severity Critical → High → Medium); migration philosophy (Replicate / Redesign / Drop / New); source→target construct glossary.
3. **L1 — System Architecture** — application topology diagram (layers from ASD); feature module breakdown mapping REDD L1 subsystems to target modules; folder structure from ASD conventions; environment configuration; build & bundling architecture; third-party dependencies (ASD-approved only).
4. **L2 — Data Model** — target-language type definitions for every REDD L2 entity; enum definitions; API DTO / request-response types; form state types; validation schemas (per ASD validation library).
5. **L3 — Component & Business Logic Design** — component hierarchy mapping REDD L4 screens to target components; component specification table (name, type, props, responsibilities, source mapping); business rule implementations (every REDD L3 rule, rewritten in target idioms); design patterns applied; state management strategy.
6. **L4 — Routing & Interaction Model** — route definitions (one per REDD L4 screen); route protection levels; navigation graph; error boundary placement; loading / Suspense strategy.
7. **L5 — Service & API Layer** — service hook / client catalogue (one per REDD L5 operation group); API endpoint definitions; error handling strategy; caching strategy.
8. **L6 — Security & Access Control** — authentication flow (addressing TDD auth debts); role-permission matrix from REDD L6; security mitigations for every Critical/High TDD item; input validation strategy.
9. **L7 — Test Specification** — unit test cases for every component and hook; integration test scenarios (Given/When/Then) for every REDD L4 screen flow; E2E scenarios for critical paths; mock data factories; coverage thresholds from ASD; CI gate configuration.
10. **Appendix — Validation Checklist** — one checklist item per architectural decision, confirming alignment with ASD.

**Rules that apply to every section:**
- All technology choices (libraries, patterns, file extensions, naming) **must** come from the ASD. Never invent a technology the ASD does not sanction.
- Every entity, rule, operation, and screen in the REDD **must** appear in the DD. Use the REDD identifiers (RULE-x, OP-xx, SCR-xx) as cross-references.
- Every Critical and High TDD item **must** have an explicit mitigation in the DD (typically in L6 or Executive Summary).
- Source-code evidence from the repo takes precedence over the REDD if they conflict. Note the discrepancy with `[Source: repo — <filename>]`.
- Use `[Source: ASD-§<section>]`, `[Source: REDD-Lx]`, `[Source: TDD-Dx]`, and `[Source: repo-<file>]` citations throughout.
- Leave **no** `[placeholder]` unfilled. If genuine information is absent, write `[Not found in inputs]`.

---

### Step 4 — Quality Gate Pass

Before writing the final output, verify every item in the Validation Checklist
(Appendix A of `DD_Template.md`):

| Gate | Check |
|---|---|
| Technology alignment | Every library and pattern matches the ASD |
| REDD coverage | Every entity, rule, screen, and operation from the REDD appears in the DD |
| TDD coverage | Every Critical/High debt item has a named mitigation |
| No open placeholders | Zero `[placeholder]` strings remain |
| Source citations | Every non-trivial claim has a `[Source: ...]` tag |
| Code-generation readiness | A developer can generate code from this document without asking a follow-up question |

Fix any failures before proceeding to output.

---

### Step 5 — Write Output

Save the populated document as:

```
DD_<RepoName>.md
```

Place it in the working directory, or as specified by the user.

---

## Output Quality Standard

The completed DD must meet this bar: **an AI code-generation agent (or a
developer) must be able to produce working, production-ready target-language
code from this document alone, with no additional context.** If any section
falls short of this standard, extract further and revise before writing the
output.
