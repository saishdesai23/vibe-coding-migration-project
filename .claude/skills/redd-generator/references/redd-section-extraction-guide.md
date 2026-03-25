# REDD Section Extraction Guide

This file is a reference for Claude when populating a REDD (Reverse-Engineered Design Document) template. Each section below maps directly to a numbered section in `REDD_Template.md` and describes precisely where to look in the codebase, what to extract, and what judgement calls to apply.

---

## INVENTORY

### Solution / Workspace Structure Table

**What to look for:**
- Top-level project/workspace definition file: `.sln` (C#), `build.gradle` / `settings.gradle` (Java/Kotlin), `package.json` workspaces (JS/TS), `Cargo.toml` workspace (Rust), `pyproject.toml` / `setup.cfg` (Python), `go.work` (Go), `Makefile` root (C/C++)
- Each sub-directory that contains its own project manifest is a separate "Project" row
- Identify the target platform from build config: `Desktop`, `Web`, `Mobile`, `CLI`, `Library`, `Service`
- Identify the app type: `UI Application`, `REST API`, `Worker/Daemon`, `Shared Library`, `Test Project`

**How to fill the table:**
- Row 1 is always the workspace/solution file itself
- Subsequent rows are each sub-project folder, named as `FolderName/FolderName` if the manifest sits inside a same-named subfolder

---

### Project [N]: Source Modules Table

**What to look for:**
- Every source file in the project directory (excluding generated, build output, and third-party vendored files)
- Classify each file by its role:
  - **Screen / Form / View / Page** — any file whose primary job is UI layout or UI event handling
  - **Controller / Presenter / ViewModel** — logic that mediates between UI and domain
  - **Service / Manager / Handler** — domain or application logic
  - **Repository / DAO / Store** — data access abstraction
  - **Model / Entity / Schema** — data structure definitions
  - **Utility / Helper / Extension** — stateless shared functions
  - **Constants / Config** — named values, enumerations, configuration keys
  - **Entry Point** — `main`, `App`, `Program`, `Application` class

**How to fill the table:**
- One row per source file; use the relative path from the project root
- Keep the "Purpose" column to a single line — what it does, not how
- For large projects (50+ files), group by subfolder and produce one table per subfolder

---

### Configuration & Resource Files

**What to look for:**
- `.env`, `.env.example`, `appsettings.json`, `application.yml`, `config.py`, `settings.py`
- Manifest files: `AndroidManifest.xml`, `Info.plist`, `web.config`, `app.config`
- Localisation: `*.resx`, `*.strings`, `*.po`, `locales/*.json`
- Schema/migration files: `*.sql`, `migrations/`, `schema.rb`, `flyway/`, `alembic/`
- CI/CD: `.github/workflows/*.yml`, `Jenkinsfile`, `.gitlab-ci.yml`, `azure-pipelines.yml`
- Container: `Dockerfile`, `docker-compose.yml`, `k8s/*.yaml`

**Rule:** Include every file that controls behaviour at runtime or build time — not source code.

---

### Summary Counts

Count precisely from the tables above:
- **Solutions / Workspaces** — count workspace definition files found
- **Projects** — count sub-project manifests found
- **Screens / Forms** — count files classified as Screen/Form/View/Page
- **Modules / Classes (non-screen)** — count all other source files
- **Resource / localisation files** — count `*.resx`, `*.strings`, locale JSON, etc.
- **Config files** — count all files in the Configuration & Resource table

---

## LAYER 1 — System Architecture

### 1.1 System Overview

**What to extract:**
- Primary README or top-level doc: read the first 100 lines
- Identify: what the system does, who uses it (end-users, admins, external systems), and the overall structure
- Describe each project's role in one paragraph each
- Note any source files that are clearly stubs (empty bodies, `TODO` / `FIXME` throughout, placeholder methods)

**Length:** 2–4 paragraphs. Do not invent functionality not evidenced in the code.

---

### 1.2 Application Entry Point

**What to look for by language:**

| Language | Entry Point Pattern |
|---|---|
| Python | `if __name__ == "__main__":` block, `main()` in `app.py` / `run.py` |
| JavaScript/Node | `"main"` field in `package.json`, `index.js`, `server.js` |
| TypeScript | Same as JS; check `"main"` in `tsconfig.json` or `package.json` |
| Java | `public static void main(String[] args)` in a class named `Main`, `App`, `Application` |
| Kotlin | `fun main()` top-level function |
| C# | `static void Main()` or top-level statements in `Program.cs` |
| Go | `func main()` in `package main` → `cmd/` directory |
| Rust | `fn main()` in `src/main.rs` |
| Ruby | `config.ru`, `bin/rails`, script entry files |

**Startup Sequence:** Trace the first 3–5 logical steps from the entry point: initialisation (config load, DI setup, DB connection), then first-run checks, then the first user-facing action.

---

### 1.3 Layer Separation

**What to assess:**
- Does the codebase have dedicated folders for `ui/`, `domain/`, `data/`, `infrastructure/`?
- Or is logic spread inside screen/controller files?
- Check if business rules appear inline in event handlers vs. in separate service classes

**Fill the concern table** by looking at where each concern *actually lives*, not where it should ideally live.

---

### 1.4 External Dependencies

**Where to find versions:**

| Language | Dependency File |
|---|---|
| Python | `requirements.txt`, `pyproject.toml [dependencies]`, `Pipfile` |
| JavaScript | `package.json` → `dependencies` + `devDependencies` |
| Java | `pom.xml` → `<dependency>`, `build.gradle` → `implementation` |
| Kotlin | `build.gradle.kts` → `implementation(...)` |
| C# | `*.csproj` → `<PackageReference>` |
| Go | `go.mod` → `require (...)` |
| Rust | `Cargo.toml` → `[dependencies]` |
| Ruby | `Gemfile` |

**Portability assessment:**
- Flag `[PORTABILITY: RISK]` for any package that is: OS-specific, tightly coupled to a specific cloud provider, or has no cross-platform equivalent
- Mark as `Low risk` for widely portable libraries (JSON parsers, date libraries, HTTP clients)

**Standard library modules:** Scan `import` / `using` / `require` statements across all files; list the most frequently used built-in modules.

---

### 1.5 External Service Connections

**What to look for:**
- Database connection strings: search for `sqlite`, `postgresql`, `mysql`, `mongodb`, `redis`, connection string patterns, DSN patterns
- File paths: hardcoded absolute paths (`/home/`, `C:\`, `/var/`, `./data/`)
- Network calls: `http://`, `https://`, API base URLs, `requests.get`, `fetch(`, `HttpClient`, `axios`
- Inter-process: named pipes, sockets, message queues

**Risk assessment:**
- `[RISK: HIGH]` — hardcoded path or credential in source file
- `[RISK: MEDIUM]` — connection loaded from config but config not validated at startup
- `[RISK: LOW]` — environment variable with documented default

---

### 1.6 Recommended Target Layer Pattern

**This section is an analytical recommendation, not extracted from code.** Based on what you found in 1.3:
- If all logic is co-located in screens → recommend extraction into 4-layer pattern
- Describe each layer's responsibility using only generic terms (no framework names)
- The "Maps from Source Codebase" column should reference actual file/folder names found

---

### 1.7 Portability Flags

**Compile all portability risks found across 1.4 and 1.5 into this register.**

Assign P-n identifiers sequentially. Common flags to look for:
- Hardcoded file system paths
- Platform-specific APIs (Windows Registry, macOS Keychain, Linux `/proc`)
- UI toolkit with no cross-platform equivalent
- Database driver tied to a single engine
- Hardcoded locale or timezone assumptions

---

## LAYER 2 — Data Model

### 2.1 Persistent Storage Overview

**What to look for:**
- SQLite: `sqlite3.connect(`, `.db` files, `DATABASE_URL=sqlite`
- PostgreSQL / MySQL: connection strings, `psycopg2`, `mysql-connector`, `pg` package
- MongoDB: `MongoClient`, `mongoose.connect`
- File-based: `open(`, `fs.readFile`, `File.ReadAllText`, flat-file paths in config
- In-memory: `dict`, `Map`, `Dictionary` used as the sole persistence mechanism
- ORM: `SQLAlchemy`, `Hibernate`, `ActiveRecord`, `Sequelize`, `Prisma`, `Entity Framework`

For initialisation: look for `CREATE TABLE`, `schema.rb`, `migration` files, or ORM model declarations — these reveal when and how the schema is set up.

---

### 2.2 Entity Catalogue

**Sources by pattern:**

| Pattern | Where to Find Entities |
|---|---|
| Raw SQL | `CREATE TABLE` statements in `.sql` files or string literals in code |
| SQLAlchemy | Classes inheriting from `Base` or `db.Model` |
| Django ORM | Classes inheriting from `models.Model` |
| Hibernate/JPA | Classes annotated `@Entity` |
| Entity Framework | Classes in `DbContext` as `DbSet<T>` properties |
| Mongoose | `new Schema({...})` definitions |
| TypeORM | `@Entity()` decorated classes |
| Prisma | `model` blocks in `schema.prisma` |
| Go structs | Structs with `db:` or `json:` tags used in repository functions |
| Plain structs/classes | Classes whose instances are serialised to storage |

**For each entity, extract:**
- Every field/column name
- Its declared type → map to canonical type using the Type Mapping Reference (Section 2.4)
- Any constraints: `NOT NULL`, `UNIQUE`, `PRIMARY KEY`, `FOREIGN KEY`, `DEFAULT`, `CHECK`
- Write invariants for: uniqueness rules, non-negativity rules, mandatory combinations

**Migration notes:** Flag any `REAL` / `float` used for money, any missing `NOT NULL` on logically required fields, any `TEXT` used where a structured type (DateTime, Enumeration) would be more appropriate.

---

### 2.3 Relationship Catalogue

**How to derive relationships:**
- `FOREIGN KEY` constraints → direct reference → describe cardinality
- ORM relationship declarations: `ForeignKey`, `OneToMany`, `ManyToMany`, `BelongsTo`, `HasMany`, `relationship()`
- If no explicit FK but one entity stores the ID of another as a plain integer field → still document as a relationship, note `[RISK: MEDIUM]` for missing referential integrity enforcement

---

### 2.4 Canonical Type Mapping Reference

**Action:** Identify the source language of the codebase. Extend the table's "Source Language Type" column with the actual type names from that language. For example:
- Python: `int`, `str`, `float`, `bool`, `datetime`, `bytes`, `None`, `Enum`
- TypeScript: `number`, `string`, `boolean`, `Date`, `Buffer`, `null`, `undefined`, `enum`
- Java: `int`/`Integer`, `String`, `double`/`Double`, `boolean`/`Boolean`, `LocalDateTime`, `byte[]`
- C#: `int`, `string`, `decimal`, `bool`, `DateTime`, `byte[]`, `enum`
- Go: `int`, `int64`, `string`, `float64`, `bool`, `time.Time`, `[]byte`
- Rust: `i32`/`i64`, `String`/`&str`, `f64`, `bool`, `chrono::DateTime`, `Vec<u8>`

---

### 2.5 Data Quality Risk Register

**Compile all data risks found during entity analysis:**
- `[RISK: HIGH]` → floating-point for monetary/financial values
- `[RISK: MEDIUM]` → DateTime stored without timezone, nullable fields used as control flags
- `[RISK: LOW]` → over-long TEXT fields with no max length, missing default values

---

## LAYER 3 — Business Logic

### 3.1 Business Rule Catalogue

**Where business rules hide:**
- Inside UI event handlers / action methods (most common in legacy codebases)
- Service / Manager / UseCase classes
- Model validators
- `if` blocks that gate a save/submit action
- Calculation functions (tax, discount, total, status derivation)

**Extraction strategy:**
1. Read every screen/controller action handler
2. For each `if` / `switch` / guard clause that enforces a domain constraint → extract as a RULE
3. For each calculation (anything involving arithmetic or string transformation on domain data) → extract as a RULE
4. For each status/workflow transition (e.g., `if status == 'PENDING' then allow`) → extract as a RULE

**Rule categories:**
- **Validation** — checks input before accepting it (format, range, presence)
- **Calculation** — derives a value from other values
- **Workflow** — controls what is allowed based on current state
- **Access Control** — gates an operation on identity/role
- **Invariant** — a condition that must always hold

**Pseudocode conventions:**
- No source-language syntax. Use `IF`, `THEN`, `ELSE`, `END IF`, `RAISE ERROR`, `RETURN`, `FOR EACH`, `BEGIN`, `END`
- Name parameters with canonical types
- Error codes in `SCREAMING_SNAKE_CASE`

---

### 3.2 State Transition Tables

**What to look for:**
- Fields named `status`, `state`, `stage`, `phase`, `lifecycle`
- Enumerations or constants that define states
- Code that checks current state before allowing an action (workflow guards)
- Only produce this table for entities that have a documented status lifecycle

---

### 3.3 Business Invariants

**Compile all invariants found during RULE extraction.** An invariant is a condition that must *always* be true, not just during one operation. Cross-reference each invariant to the RULE that enforces it.

---

### 3.4 Domain Constants

**What to look for:**
- Files named `constants.py`, `Constants.java`, `enums.ts`, `config.go`, `AppConstants.kt`
- Top-level `const` / `final static` / `readonly` declarations used in business logic
- Magic numbers or strings that appear in multiple places — list them even if not centralised

---

## LAYER 4 — Interaction Model

### 4.1 Screen Inventory

**What counts as a screen:**
- Any file whose primary job is rendering UI and handling user input
- Forms, dialogs, pages, views, panels, modals
- Assign `SCR-01`, `SCR-02` … in order of likely user journey (start screen first)

**Entry trigger:** What causes this screen to appear? Application launch, user action, navigation from another screen, deep link, error condition?

---

### 4.2 Screen Specifications

**For each screen, extract:**

1. **Data displayed** — what fields from which entities are shown? Read the layout/render code to find field bindings
2. **User actions** — every button, form submit, link, gesture, or keyboard shortcut that triggers logic
3. For each action:
   - What guard/precondition runs before the action executes?
   - What service/repository call is made?
   - What happens on success (navigation, message, state update)?
   - What happens on failure (error display, retry)?

**Pseudocode:** Write a `PROCEDURE` block for each action. Reference RULE-n and OP-nn from Layer 3 and Layer 5 where applicable.

---

### 4.3 Navigation Graph

**How to derive:**
- Look for navigation calls: `navigate(`, `pushScreen(`, `router.push(`, `startActivity(`, `segue`, `window.location`
- Map every `Screen A → event → Screen B` relationship found
- Include back navigation and error loops (e.g., failed login stays on login screen with error shown)

Use ASCII tree format: `[SCR-01 Name] --[event]--> [SCR-02 Name]`

---

## LAYER 5 — Service Operations Catalogue

### 5.1 Operations Summary

**What counts as an operation:**
- Any discrete unit of work that reads from or writes to persistent storage or an external service
- Typically found in: Repository methods, DAO methods, Service methods that call storage
- One operation per logical action (e.g., `CreateUser`, `GetUserById`, `UpdatePassword`, `DeleteSession`)

**Type classification:**
- `COMMAND` — changes state: creates, updates, deletes, or triggers a side effect
- `QUERY` — reads state only, no side effects

---

### 5.2 Operation Records

**For each operation, extract:**

- **Inputs:** every parameter passed to the function/method → canonical type → validation rule
- **Outputs:** return type and fields → canonical type
- **Preconditions:** what must be true before it runs (check `if` guards at the top of the function)
- **Postconditions:** what is guaranteed after success (record created, field updated, etc.)
- **Error states:** every `raise`, `throw`, `return error`, `reject` path → define an error code

**Pseudocode:** Mirror the actual logic but in language-agnostic pseudocode. Replace ORM calls with generic `[Repository].create(...)`, `[Repository].findById(...)`, `[Repository].update(...)`, `[Repository].delete(...)` patterns.

---

## LAYER 6 — Security & Access Control

### 6.1 Role Definitions

**What to look for:**
- Enumerations or constants named `Role`, `UserRole`, `Permission`, `AccessLevel`
- Conditional logic that branches on `user.role`, `currentUser.isAdmin`, `hasPermission()`
- If no roles exist → document a single implied role (e.g., `AUTHENTICATED_USER`)

---

### 6.2 Access Control Matrix

**How to build it:**
- List every operation from Layer 5 as a row
- List every role from 6.1 as a column, plus `Unauthenticated`
- For each cell: `ALLOW` if the code permits that role to invoke that operation, `DENY` otherwise
- If no access control exists → all cells are `ALLOW` — flag this as `[RISK: CRITICAL]` in 6.4

---

### 6.3 Authentication & Session Flow

**What to look for:**
- Login / sign-in handlers
- Password comparison logic (is it hashed? `bcrypt`, `argon2`, `pbkdf2`, or plaintext?)
- Session creation: what is stored, where (cookie, token, in-memory, DB)?
- Session validation: is it checked on every protected operation?
- Logout: is the session invalidated server-side?

**Fill the three pseudocode blocks** (Authenticate, ValidateSession, Authorise) using `PROCEDURE...BEGIN...END` format. Do not use any framework-specific syntax.

---

### 6.4 Security Risk Register

**Systematic scan — search the entire codebase for each of these patterns:**

| Risk Type | What to Search For | Severity |
|---|---|---|
| SQL / query injection | String concatenation into query/command | `[RISK: CRITICAL]` |
| Hardcoded credential | `password =`, `secret =`, `api_key =` with literal string value | `[RISK: CRITICAL]` |
| Plaintext password storage | Password stored/compared without hash function | `[RISK: CRITICAL]` |
| Hardcoded absolute path | `C:\`, `/home/`, `/var/` in source code | `[RISK: HIGH]` |
| Missing input validation | User input passed directly to storage without sanitisation | `[RISK: HIGH]` |
| No session expiry | Session created with no expiry timestamp | `[RISK: HIGH]` |
| Sensitive data in logs | `print(password)`, `console.log(token)`, `log.info(credential)` | `[RISK: HIGH]` |
| Missing authorisation check | Operation callable without role/permission check | `[RISK: HIGH]` |
| Insecure default config | Debug mode enabled, verbose error messages in production config | `[RISK: MEDIUM]` |

Assign sequential `SEC-n` identifiers. For each finding: quote the exact source file and method name.

---

### 6.5 Sensitive Data Inventory

**What counts as sensitive:**
- `PII` — name, email, phone, address, date of birth, national ID
- `Financial` — account numbers, card numbers, balances, transaction amounts
- `Credential` — passwords, PINs, tokens, API keys, secrets

For each sensitive field found in the entity catalogue (Layer 2): document how it is currently handled and what the required handling should be.

---

## LAYER 7 — Test Specification

### 7.1 Unit Test Catalogue

**How to derive test cases:**
- Each RULE from Layer 3 → at least one success test + one failure test per error path
- Group tests by domain area (the same grouping as the RULE categories)
- Use `UT-[XX]-nn` format where `XX` is a 2-letter domain abbreviation (e.g., `UT-AU-01` for Authentication)

**Given/When/Then:**
- **Given** — system state (entity exists / does not exist, user is authenticated / not)
- **When** — the operation invoked with specific inputs (reference OP-nn)
- **Then** — the expected outcome (entity created, error raised, value returned)

---

### 7.2 E2E User Journey Specifications

**How to derive journeys:**
- Each meaningful end-to-end flow a user would complete (e.g., Register → Login → Create Record → View Record → Logout)
- Derive from the navigation graph in Layer 4.3
- Each journey should cross at least 2 screens and involve at least one COMMAND operation

---

### 7.3 Integration Test Map

**Format:** ASCII tree grouping operations by domain area. Under each operation list the result codes it must handle: `success` + every error code from its Layer 5 error states table.

---

### 7.4 Edge Case Register

**Sources of edge cases:**
- Boundary conditions on validated fields (minimum/maximum values, empty strings, null)
- Concurrent modification scenarios (if multiple users share data)
- Empty state (no records exist yet)
- Large data (max-length strings, large result sets)
- Clock/timezone edge cases (midnight, DST transitions, date arithmetic)
- Enumeration boundaries (invalid enum value passed)

Assign sequential `EC-n` identifiers.

---

## QUALITY GATES — Final Check Before Output

Before producing the final populated document, verify every item in the template's **QUALITY GATES CHECKLIST**:

- [ ] No source-language syntax anywhere (no `def`, `class`, `fn`, `func`, `var`, `let`, `const`, `:=` etc.)
- [ ] All types use only canonical vocabulary: `Integer`, `Text`, `Decimal`, `Boolean`, `DateTime`, `Blob`, `Null`, `Enumeration`
- [ ] Every ENTITY block has: Attributes table, Invariants list, Migration notes
- [ ] Every RULE block has: Category, Trigger, Source, PROCEDURE pseudocode
- [ ] Every SCREEN block has: Entry/Exit conditions, Data displayed table, ACTION blocks with pseudocode
- [ ] Every OPERATION block has: Input table, Output table, Preconditions, Postconditions, Error states, Pseudocode
- [ ] Layer 6 has PROCEDURE pseudocode for: Authentication, Session Validation, Authorisation
- [ ] No target-technology references (no HTTP method names, no serialisation format names, no named frameworks or libraries)
- [ ] All injection risks are flagged `[RISK: CRITICAL]` in SEC register
- [ ] All hardcoded credentials and paths appear in both L1.7 and L6.4
- [ ] Every source screen module has a SCREEN: block in L4
- [ ] All cross-references use `(→ Lx.Identifier)` notation
- [ ] Every placeholder `[bracket]` from the template has been replaced or marked `[Not found in codebase]`
- [ ] Document Metadata table is filled (date, analyst name, template version)
