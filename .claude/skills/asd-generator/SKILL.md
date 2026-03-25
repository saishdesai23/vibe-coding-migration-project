---
name: asd-generator
description: "Generate an Architecture Standards Document (ASD) from a set of reference links pointing to official language or framework documentation. Use this skill whenever the user provides documentation URLs and asks to create, generate, produce, or build an Architecture Standards Document, ASD, architecture doc, or architecture standards. Also trigger when the user says things like 'populate the ASD template', 'fill in the architecture document from these links', or 'create architecture standards for [technology]'. The output is a fully populated markdown ASD file."
---

# ASD Generator

Generates a populated Architecture Standards Document (ASD) from official documentation links, using a technology-agnostic template as the base structure.

## Directory Layout

```
<working-directory>/          ← source repo (current directory when skill runs)
├── Reference_Links.md        ← input: list of reference URLs
├── ... source code ...
└── [Technology]-ASD.md       ← output written here

.claude/
└── skills/asd-generator/     ← this skill
    ├── SKILL.md
    ├── assets/ASD_Template.md
    └── references/asd-section-extraction-guide.md
```

**Source repo:** the current working directory (`pwd`)
**Output:** `./[Technology]-ASD.md` in the current working directory

## Inputs

| Input | Description |
|---|---|
| `Reference_Links.md` | A markdown file whose **first line explicitly declares the language/framework** in the format `language/framework` (e.g., `TypeScript/React`), followed by one or more URLs pointing to official documentation. |
| `ASD_Template.md` | The base template, located at `assets/ASD_Template.md`. |

## Output

| Output | Description |
|---|---|
| `[Technology]-ASD.md` | Fully populated ASD saved to the root of the current working directory. |

## Assets & Reference Files

| File | Purpose |
|---|---|
| `Reference_Links.md` | Input file — first line declares the language/framework in `language/framework` format (e.g., `TypeScript/React`); remaining lines are reference URLs. Read at Step 1. |
| `assets/ASD_Template.md` | Base template — read this first. |
| `references/asd-section-extraction-guide.md` | Section-by-section extraction and fallback map — consult for every section. |

## Step-by-Step Workflow

### Step 1 — Read the template and extraction guide

Before doing anything else:

```
view Reference_Links.md
view assets/ASD_Template.md
view references/asd-section-extraction-guide.md
```

> **Important:** The **first line** of `Reference_Links.md` explicitly declares the target technology in the format `language/framework` (e.g., `TypeScript/React`). Read this line first — it is the authoritative source for `[Technology]`. Do not infer the technology from the URLs alone.

The template defines the document structure. The extraction guide maps each section to the correct source URLs and provides fallback content when official docs are silent.

### Step 2 — Identify and announce the technology

The first line of `Reference_Links.md` declares the target technology in `language/framework` format (e.g., `TypeScript/React`, `Python/Django`, `Java/Spring`). Parse this line to extract both the **language** and the **framework**. Use the framework as `[Technology]` for the ASD title and filename — do not attempt to infer it from the URL domains. Use the identification table in `references/asd-section-extraction-guide.md` only as a cross-check or fallback if the first line is absent.

**After reading the first line, explicitly call it out to the user before proceeding**, for example:

> 🔍 Detected language/framework: **TypeScript/React**. Proceeding to generate the React Architecture Standards Document.

If the first line is missing, does not follow the `language/framework` format, or is ambiguous, stop and ask the user to confirm the technology before continuing.

Set `[Technology]` for all document titles, section headers, and the output filename accordingly.

### Step 3 — Fetch reference content

Use `web_fetch` to retrieve each reference URL from `Reference_Links.md`. Fetch all links before writing — don't interleave fetching and writing.

**Fetching tips:** fetch the full page without truncating; if a page has sub-sections linked (e.g., an index page links to individual sub-pages), also fetch 2–3 of the most architecturally relevant sub-pages; look for design philosophy paragraphs, "rules" callouts, "pitfall" warnings, and API reference signatures.

### Step 4 — Map content to template sections

For each section of the template, consult `references/asd-section-extraction-guide.md` to know which fetched URL(s) are most relevant, what concepts/rules to look for, and what fallback content to apply if the official docs are sparse.

**Priority order:** direct quote or paraphrase from official docs (preferred — cite the source URL); well-established community convention for the technology (label as such); baseline template text adapted to the technology.

Never leave a section entirely empty. If official docs provide nothing for a section, apply the fallback from the extraction guide and note it as community convention or general best practice.

### Step 5 — Write the ASD

Populate `assets/ASD_Template.md` section by section. Replace every `[placeholder]` with appropriate content.

**Document header:** set technology name, version as `1.0`, status as `Draft`, date as current month/year.

**Technology-specific adaptations required in every ASD:**

| Template Element | What to Adapt |
|---|---|
| Document title | `[Technology] Architecture Standards Document` |
| Section 1 — Core Design Principles | Ground each principle in the technology's actual design model |
| Section 2 — Project Structure & Organization | Use the technology's real file extensions and directory conventions |
| Section 3 — Component & Module Standards | Reflect the technology's actual component/module model |
| Section 4 — State Management Patterns | List the technology's actual state primitives and libraries |
| Section 5 — Data Access & API Patterns | Reference the technology's standard data-fetching and API client patterns |
| Section 6 — Routing & Navigation | Name the standard routing library and conventions for the technology |
| Section 7 — Security Standards | Apply security rules relevant to the technology's runtime and ecosystem |
| Section 8 — Accessibility Standards | Reference accessibility tooling and patterns applicable to the technology |
| Section 9 — Performance Standards | Reference the technology's actual performance optimization APIs and metrics |
| Section 10 — Testing Standards | Reference the technology's actual test runner, assertion library, and mocking approach |
| Section 11 — CI/CD & Code Quality Standards | Include linting, formatting, and type-checking tools for the technology |
| Section 12 — Error Handling & Observability | Reference the technology's error boundary patterns and logging conventions |
| Section 13 — Architecture Decision Records | Keep baseline ADR structure; add technology-specific ADR examples where relevant |
| Section 14 — Technology Addendum Framework | Update the example addenda list to reflect the current technology stack |
| Glossary | Add technology-specific terms alongside the baseline glossary entries |
| Appendix A — Quick Reference | Update all quick-reference rules to be technology-specific |

Preserve the baseline structure — do not remove any sections. Where a section is less relevant for the technology (e.g., routing for a server-side language), note the difference and provide the technology's equivalent concept.

### Step 6 — Save and present the output

Save the completed ASD to `./[Technology]-ASD.md` in the current working directory and call `present_files` to share it.

## Quality Gate

Before presenting the output, verify against the checklist in `references/asd-section-extraction-guide.md` (Quality Checklist section). Every item must be checked.
