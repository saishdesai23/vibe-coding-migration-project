# Vibe Coding Migration Project

## Overview

This project is a **language-agnostic application migration pipeline**. It takes any
source code repository — regardless of language or framework — and produces a fully
generated, tested, and evaluated target application in a different technology stack.

The source language, target language, and target framework are **not predetermined**.
They are discovered and decided at runtime by the pipeline:
- The **source language** is detected by the system-architect agent when it reads the repository.
- The **target language and framework** are determined by the ASD, which is generated
  from reference documentation links provided by the user in `Reference_Links.md`.
- The **tech suffix** for the generated repo is derived from the target language at
  code-generation time.

The pipeline is automated through 4 agents and 12 skills orchestrated in 3 phases.

---

## Project Structure

```
<ProjectRoot>/
├── CLAUDE.md                          # This file — project-level instructions
├── .claude/
│   ├── agents/
│   │   ├── orchestrator.md            # Launches all 3 agents sequentially
│   │   ├── system-architect.md        # Phase 1: Source → REDD, TDD, ASD, DD + evals
│   │   ├── frontend-developer.md      # Phase 2: DD → Generated repo + code eval
│   │   ├── tester.md                  # Phase 3: Repo → Tests + test report + eval
│   │   └── handoff/                   # File-based handoff between agent sessions
│   │       ├── HANDOFF_TEMPLATE.md    # Reference format for handoff files
│   │       ├── HANDOFF_PHASE1.md      # (runtime) Written by system-architect
│   │       ├── HANDOFF_PHASE2.md      # (runtime) Written by frontend-developer
│   │       └── HANDOFF_PHASE3.md      # (runtime) Written by tester
│   └── skills/                        # 12 skills (6 generators + 6 evaluators)
│       ├── redd-generator/            # Reverse-engineer design doc from source
│       ├── redd-generator-eval/
│       ├── tdd-generator/             # Document technical debt from source
│       ├── tdd-generator-eval/
│       ├── asd-generator/             # Architecture standards from reference links
│       ├── asd-generator-eval/
│       ├── dd-generator/              # Design document from REDD + TDD + ASD
│       ├── dd-generator-eval/
│       ├── code-generator/            # Generate code repo from DD
│       ├── code-generator-eval/
│       ├── test-generator/            # Generate tests for generated repo
│       └── test-generator-eval/
├── <SourceRepo>/                      # SOURCE REPO (read-only) — any language
│   ├── <source code>                  # Could be VB.NET, Java, Python, COBOL, etc.
│   ├── Reference_Links.md            # User-provided target framework doc URLs
│   └── ...                            # Phase 1 outputs (REDD, TDD, ASD, DD, evals)
└── <SourceRepo>-<tech>/              # GENERATED REPO (output of Phase 2)
    ├── src/                           # Generated source code in target language
    ├── tests/                         # Generated tests (output of Phase 3)
    ├── DD_<SourceRepo>.md             # Copy of DD for reference
    └── <manifest>                     # package.json, pyproject.toml, pom.xml, etc.
```

---

## Pipeline Flow

```
<SourceRepo>/
       │
       ▼
Phase 1: system-architect
       │  Reads source code (any language)
       │  Generates REDD, TDD from source
       │  Generates ASD from Reference_Links.md (determines target language)
       │  Generates DD combining REDD + TDD + ASD
       │  Writes HANDOFF_PHASE1.md
       │
       │ DD_<AppName>.md
       ▼
Phase 2: frontend-developer
       │  Reads DD (which specifies the target language/framework)
       │  code-generator detects target language from DD
       │  Creates <AppName>-<tech>/ repo with full source code
       │  Writes HANDOFF_PHASE2.md
       │
       │ "<AppName>-<tech>/"
       ▼
Phase 3: tester
       │  Reads generated repo (detects test framework from manifest)
       │  Generates tests appropriate to the target language
       │  Writes HANDOFF_PHASE3.md
       │
       ▼
Pipeline Summary
```

Each agent runs in a **separate claude session** to avoid context window limits.
State passes between sessions via handoff files in `.claude/agents/handoff/`.

---

## How to Run

### Full pipeline (all 3 phases)
```bash
claude --system .claude/agents/orchestrator.md "Run pipeline on <SourceRepo>"
```

### Individual agents
```bash
# Phase 1 — analyse any source repo
claude --system .claude/agents/system-architect.md "Run system-architect agent on <SourceRepo>"

# Phase 2 — generate code from an existing DD
claude --system .claude/agents/frontend-developer.md "Run frontend-developer agent on <SourceRepo>/DD_<AppName>.md"

# Phase 3 — generate tests for an existing generated repo
claude --system .claude/agents/tester.md "Run tester agent on <AppName>-<tech>"
```

### Individual skills (triggered in conversation)
```
"generate a REDD from the repo"           → redd-generator
"generate tests for the repo"             → test-generator
"evaluate the generated tests"            → test-generator-eval
"evaluate the generated code"             → code-generator-eval
"generate code from the design doc"       → code-generator
```

---

## Language Detection Points

The pipeline discovers languages at specific stages — nothing is hard-coded:

| Stage | What is detected | How |
|---|---|---|
| Phase 1 — REDD | Source language | system-architect reads source file extensions, manifests, project files |
| Phase 1 — ASD | Target language + framework | asd-generator reads `Reference_Links.md` URLs provided by user |
| Phase 1 — DD | Target tech stack confirmed | dd-generator combines ASD (target) with REDD (source) + TDD (debt) |
| Phase 2 — code-generator | Tech suffix for repo name | Reads DD Section 1 "Technology Stack" → maps to suffix table |
| Phase 3 — test-generator | Test framework | Reads manifest (`package.json` → Vitest, `pyproject.toml` → pytest, etc.) |

### Supported Target Languages (code-generator suffix table)

| DD Target Language | Repo Suffix | Manifest |
|---|---|---|
| TypeScript / Node | `-typescript` | `package.json` |
| JavaScript / Node | `-javascript` | `package.json` |
| Python | `-python` | `pyproject.toml` |
| Java | `-java` | `pom.xml` |
| C# / .NET | `-csharp` | `*.csproj` |
| Go | `-go` | `go.mod` |
| Rust | `-rust` | `Cargo.toml` |
| Ruby | `-ruby` | `Gemfile` |

---

## Constraints

- **Source repos are read-only.** Never modify original source code files. Phase 1
  documents (REDD, TDD, ASD, DD) are written into the source repo directory, but
  the source code itself is never changed.
- **Generated repos are the output.** All generated code goes to a new directory
  named `<AppName>-<tech>/` at the same level as the source repo.
- **No hard-coded secrets.** All environment configuration uses `.env` files.
  Never commit `.env` — only `.env.example`.
- **Tests must pass.** The test-generator skill requires all tests to pass before
  completing. Failing tests are either fixed or skipped with documented reasons.
- **Discover, don't assume.** Agents must detect languages, frameworks, and file
  paths at runtime. Never hard-code technology choices.

---

## Naming Conventions

| Artifact | Pattern | Example |
|---|---|---|
| Source repo | `<AppName>/` | `MyApp/` |
| Generated repo | `<AppName>-<tech>/` | `MyApp-typescript/` |
| Reference links | `<AppName>/Reference_Links.md` | `MyApp/Reference_Links.md` |
| Design Document | `DD_<AppName>.md` | `DD_MyApp.md` |
| Design Document Evaluation | `DD_EVAL_<AppName>.md` | `DD_EVAL_MyApp.md` |
| Reverse-Engineering Design Document | `REDD_<AppName>.md` | `REDD_MyApp.md` |
| Reverse-Engineering Design Document Evaluation | `REDD_EVAL_<AppName>.md` | `REDD_EVAL_MyApp.md` |
| Technical Debt Document | `TDD_<AppName>.md` | `TDD_MyApp.md` |
| Technical Debt Document Evaluation | `TDD_EVAL_<AppName>.md` | `TDD_EVAL_MyApp.md` |
| Architecture Standards Document | `<TechStack>-ASD.md` | `React-ASD.md` |
| Architecture Standards Document Evaluation | `ASD_EVAL_<TechStack>.md` | `ASD_EVAL_React.md` |
| Code Generation Evaluation | `EVAL_<repo>_<date>.md` | `EVAL_MyApp-typescript_20260325.md` |
| Test Generation Report | `TEST_REPORT_<repo>_<date>.md` | `TEST_REPORT_MyApp-typescript_20260325.md` |
| Test Generation Evaluation | `TEST_GEN_EVAL_<repo>_<date>.md` | `TEST_GEN_EVAL_MyApp-typescript_20260325.md` |
| Handoff files | `HANDOFF_PHASE<N>.md` | `HANDOFF_PHASE1.md` |

---

## Reference Links (User-Provided Input)

Each source repo must contain a `Reference_Links.md` file that lists documentation
URLs for the **target** framework/language. The ASD generator reads these links to
determine architecture standards for the target platform.

The content of `Reference_Links.md` determines the target technology:
- React docs → target is React (language depends on whether TypeScript docs are also included)
- Django docs → target is Python/Django
- Spring Boot docs → target is Java/Spring
- .NET docs → target is C#/.NET

If no `Reference_Links.md` is found, the ASD generator will ask the user which
target technology to use.

---

## Context Window Management

Each agent runs in an isolated claude session to prevent context overflow:

| Component | Estimated Tokens | Session |
|---|---|---|
| Orchestrator | ~9K | Main session (reads only handoff files) |
| system-architect | ~500K | Session 1 (isolated, released on completion) |
| frontend-developer | ~300K | Session 2 (isolated, released on completion) |
| tester | ~400K | Session 3 (isolated, released on completion) |

The orchestrator never reads source code, design documents, or generated repos.
It reads only the three handoff files (~100 lines each) and runs `ls` commands
to verify paths exist.
