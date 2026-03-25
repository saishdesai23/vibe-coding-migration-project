---
name: code-generator
description: >
  Generate a fully working code repository from a Design Document (named DD_RepoName,
  in .md or .pdf format). Use this skill whenever the user wants to implement, build,
  scaffold, or generate code from a design document, REDD, or architecture doc,
  regardless of target language. Trigger on phrases like "generate code from the
  design doc", "implement this DD", "build the repo from the design document",
  "scaffold from the REDD", "code this up using the DD", or any request that pairs
  a design document with code generation. Also trigger when the user says "use the
  design document to create a new repo", "copy the DD and create a project", or
  references a DD_ file alongside a desired programming language or output directory.
---

# Code Generator

Generate a complete, working code repository from a Design Document (`DD_<RepoName>`).
The skill reads the target language declared in the document, scaffolds a new repo in
the main working directory, and implements every layer described in the document.

---

## Inputs

| Input | Description |
|---|---|
| `DD_<RepoName>` | Design document file (`.md` or `.pdf`). Path provided by the user or discoverable in the source repo. |
| Source repo path | Directory that contains the DD (optional — used to locate the file if a full path is not given). |
| Output directory | Parent directory of the source repo (one level up from source_repo). This is the "main directory". Derived automatically as `$(dirname <source_repo>)`. |

If the design document cannot be found, ask the user for its path before proceeding.

---

## Reference Files

Read these before coding:

- **`references/layer-implementation-guide.md`** — Maps every REDD/DD layer to concrete file types, folder conventions, and code patterns for each supported language.
- **`references/language-scaffolds.md`** — Canonical project skeletons (directory layout + manifest) for Python, TypeScript/Node, Java, C#, Go, Rust, and Ruby.

---

## Step-by-Step Process

### Step 1 — Locate and Copy the Design Document

1. Identify the DD file. It follows the naming convention `DD_<RepoName>` (markdown or PDF).
2. Search the source repo directory:
   ```bash
   find <source_repo> -maxdepth 3 -iname "DD_*" | head -20
   ```
3. Derive the **main directory** (one level above the source repo) and compose the output repo name by appending the tech stack as a suffix:
   ```bash
   MAIN_DIR=$(dirname "<source_repo>")
   REPO_NAME=<RepoName>               # extracted from the DD filename / title
   TECH_SUFFIX=<language-or-stack>    # lowercase, e.g. python | typescript | go | java | csharp | rust | ruby
   OUTPUT_REPO="${REPO_NAME}-${TECH_SUFFIX}"
   OUTPUT_DIR="$MAIN_DIR/$OUTPUT_REPO"
   ```
   **Naming convention:** `<RepoName>-<tech>` — all lowercase, hyphen-separated.

   | DD language | Suffix to use |
   |---|---|
   | Python | `python` |
   | TypeScript / Node | `typescript` |
   | JavaScript / Node | `javascript` |
   | Java | `java` |
   | C# / .NET | `csharp` |
   | Go | `go` |
   | Rust | `rust` |
   | Ruby | `ruby` |

   Example: source repo `/home/claude/projects/MyApp`, target language Python →
   new repo created at `/home/claude/projects/MyApp-python`.
4. Copy the DD into the new output directory so the generated repo is self-contained:
   ```bash
   mkdir -p "$OUTPUT_DIR"
   cp "<source_dd_path>" "$OUTPUT_DIR/DD_<RepoName>.md"
   ```
5. If the file is a PDF, extract text with `pdftotext` before parsing:
   ```bash
   pdftotext "<source_dd_path>" "$OUTPUT_DIR/DD_<RepoName>.txt"
   ```

---

### Step 2 — Parse the Design Document

Read the DD and extract the following. Consult `references/layer-implementation-guide.md`
for the canonical location of each field in a REDD-style document.

| Field | Where to find it |
|---|---|
| **Repo name** | Document title or metadata header |
| **Target language** | Section 1 (System Overview) → "Implementation Language" or "Technology Stack" field. If absent, scan Section 1.4 (Dependencies) for the dominant language runtime. |
| **Architecture style** | Section 1 → "Recommended Architecture" |
| **Entities / data models** | Section 2 (Persistent Storage) |
| **Business rules** | Section 3 (Business Logic) |
| **Screens / API endpoints** | Section 4 (UI) or Section 5 (Operations) |
| **Auth & roles** | Section 6 (Security) |
| **Test cases** | Section 7 (Testing) |

If the target language is not stated anywhere, ask the user before proceeding.

---

### Step 3 — Create the Output Repository

1. Use `$OUTPUT_DIR` derived in Step 1 (already created). Change into it:
   ```bash
   cd "$OUTPUT_DIR"
   ```

2. Read `references/language-scaffolds.md` and apply the canonical scaffold for the
   detected language. This includes:
   - Standard folder layout (`src/`, `tests/`, `config/`, etc.)
   - Package manifest (`package.json`, `pyproject.toml`, `pom.xml`, `go.mod`, etc.)
   - `.gitignore` appropriate to the language
   - `README.md` with project name, purpose (from DD summary), and setup instructions

3. Initialise git:
   ```bash
   git init
   git add .
   git commit -m "chore: initial scaffold from DD_<RepoName>"
   ```

---

### Step 4 — Implement Layer by Layer

Work through the DD in layer order. For each layer, consult
`references/layer-implementation-guide.md` for per-language code patterns.

#### Layer 2 — Data Models
- Create one file per entity in the appropriate model/entity folder.
- Use the canonical type mapping from the DD (Integer → `int`/`Int32`/etc. per language).
- Add schema migration files if the language ecosystem uses them.

#### Layer 3 — Business Logic
- Implement each business rule as a function/method in a `services/` or `domain/` module.
- Preserve the rule identifiers from the DD as code comments (`// RULE-01: ...`).
- Implement state-machine transitions where described.

#### Layer 4 — API / UI Layer
- REST APIs: one router/controller file per resource group.
- CLI: one command file per described command.
- UI: one component/view file per screen described in the DD.
- Map every DD operation (`OP-xx`) to a concrete handler function.

#### Layer 5 — Persistence / Repository Layer
- One repository/DAO class per entity.
- Implement every operation listed in Layer 5 of the DD.
- Use a stub/in-memory implementation if no specific DB is named.

#### Layer 6 — Auth & Security
- Implement role-based guards as described in the DD's access-control matrix.
- Add middleware / decorators for auth flows described in the pseudocode.
- Redact or stub sensitive values — never hard-code secrets.

#### Layer 7 — Tests (Deferred to Phase 3)
- **Do not implement test cases.** The tester agent (Phase 3) generates comprehensive
  tests that would replace any stubs created here.
- Create the language-standard test folder (`tests/`, `spec/`, `src/test/`, etc.) so
  the directory structure is ready for Phase 3.
- Add a single placeholder file in the test folder:
  ```
  # Tests
  Tests for this repository are generated by the tester agent (Phase 3 of the pipeline).
  Run the test-generator skill to populate this directory.
  ```

---

### Step 5 — Final Wiring and Verification

1. Wire all layers together at the entry point (`main.*`, `app.*`, `index.*`).
2. Run a syntax / compile check appropriate to the language:
   ```bash
   # Python
   python -m py_compile $(find src -name "*.py")

   # TypeScript
   npx tsc --noEmit

   # Go
   go build ./...

   # Java (Maven)
   mvn compile -q

   # Rust
   cargo check
   ```
3. **Do not run tests.** Test generation and execution is handled by the tester agent
   in Phase 3. Running tests here would execute against an empty test directory.
4. If the compile check fails, attempt to fix the errors. **Retry up to 3 times.**
   After 3 failed fix-compile cycles, mark the failing files with
   `TODO(DD): compilation error — <error message>` and proceed to Step 6.
   Logic gaps (missing business rules due to incomplete DD sections) are acceptable
   — mark them with `TODO(DD): <reason>` comments.

---

### Step 6 — Commit and Summarise

1. Final commit:
   ```bash
   git add -A
   git commit -m "feat: implement all DD layers for <RepoName>"
   ```

2. Print a summary table:

| Layer | Files created | Status |
|---|---|---|
| Scaffold | manifest, .gitignore, README | ✅ |
| Data Models | … | ✅ / ⚠️ partial |
| Business Logic | … | ✅ / ⚠️ partial |
| API/UI | … | ✅ / ⚠️ partial |
| Persistence | … | ✅ / ⚠️ partial |
| Auth/Security | … | ✅ / ⚠️ partial |
| Tests | test folder + placeholder | ⏳ deferred to Phase 3 |

Flag any DD sections that were absent or ambiguous with ⚠️ and explain what was
stubbed and why. If compilation errors remain after 3 fix attempts, list the
failing files and error messages.

---

## Quality Bar

The generated repo must satisfy:

- ✅ Compiles / passes syntax check with zero errors
- ✅ All entity names match the DD exactly
- ✅ Every `OP-xx` from the DD has a corresponding function
- ✅ Every business rule has a corresponding `RULE-xx` comment
- ✅ README explains how to run the project from scratch
- ✅ No hard-coded secrets or credentials
- ✅ DD file is present in the repo root

---

## Edge Cases

| Situation | Action |
|---|---|
| DD has no language specified | Ask user before Step 3 |
| DD is a PDF | Use `pdftotext` to extract; fall back to OCR note if extraction fails |
| Multiple source languages in DD | Use the primary runtime; note others in README |
| Output directory already exists | Warn user; ask to overwrite or pick a new name |
| DD section is missing or empty | Stub the layer with `TODO(DD):` comments; flag in summary |
| Compilation fails after generation | Retry fix-compile up to 3 times; if still failing, mark with `TODO(DD): compilation error` and proceed |
