# [System Name] - Technical Debt Assessment Report

**Repository:** `[repository-name]`
**Date of Assessment:** `[YYYY-MM-DD]`
**Analyst:** `[Name / AI Agent]`
**Report Version:** `1.0`

---

## 1. Executive Summary

[Write 4–6 paragraphs for a non-technical stakeholder. No jargon. Keep to one page.]

[**System Overview paragraph:** What the application does, its approximate size, the technology stack, and who uses it.]

The most urgent concerns for any stakeholder are:

- **[Critical finding #1]** — [one sentence on why it is urgent]
- **[Critical finding #2]** — [one sentence on why it is urgent]
- **[Critical finding #3]** — [one sentence on why it is urgent]
- **[Critical finding #4]** — [one sentence on why it is urgent]
- **[Critical finding #5]** — [one sentence on why it is urgent]

The overall technical debt posture is **[Critical / High / Medium / Low]**. [One sentence on recommended starting point.]

---

## 2. Repository Overview (Phase 1 Results)

### 2.1 Solution Structure

| Item | Value |
|------|-------|
| Solution / root file | `[e.g., MyApp.sln / package.json / pom.xml]` |
| Build toolchain | `[e.g., MSBuild / Maven / webpack / Gradle]` |
| Number of projects / modules | `[N]` |
| Total source files | `[N]` |
| Total LOC (all files) | `[N]` |
| Estimated non-generated LOC | `~[N]` |

**Projects / Modules:**

| Project / Module | Runtime / Framework | Output Type | EOL? | LOC |
|------------------|--------------------| ------------|------|-----|
| `[Module 1]` | `[e.g., net8.0 / Node 20 / Java 21]` | `[e.g., executable / library / service]` | `[Yes / No / Soon]` | `[N]` |
| `[Module 2]` | | | | |

[Note any inter-project dependencies or the absence thereof.]

### 2.2 Target Runtime / Framework

[State the runtime version, its support status, and end-of-life date if applicable. Flag anything EOL or within 12 months of EOL.]

### 2.3 Lines of Code Per File (Flagged Files > [N] LOC)

| File | LOC |
|------|-----|
| `[path/to/file]` | `[N]` |

[If no files exceed the threshold, state: "No files exceed [N] LOC."]

### 2.4 Package / Dependency Inventory

**[Project / Module name]:**

| Package | Version | Status |
|---------|---------|--------|
| `[package-name]` | `[x.y.z]` | `[e.g., Outdated (current: N.x) / CVE-XXXX / Abandoned / OK]` |

[Repeat table per project if multiple. Note whether a lock file / manifest format is used (positive if yes).]

### 2.5 Database Access Patterns

- **Database engine:** `[e.g., PostgreSQL / SQLite / MySQL / MongoDB]`
- **Access pattern:** `[e.g., raw SQL via driver / ORM / query builder]`
- **ORM / abstraction in use:** `[None / name of ORM or library]`
- **Connection string location:** `[e.g., hardcoded in source / environment variable / secrets manager]`
- **Injection risk:** `[Yes — string-concatenated SQL found / No — parameterized queries used throughout]`

### 2.6 Configuration Files

| File | Purpose |
|------|---------|
| `[config file path]` | `[description]` |

### 2.7 Test Projects

[Describe test projects, frameworks, and estimated coverage. If none exist, state: "No automated test infrastructure was found. There is zero test coverage."]

### 2.8 Code Quality Tooling

[List linters, formatters, static analysis tools, and type-checking configurations found — or their absence.]

---

## 3. Dimension Assessments

> **Priority Score** = `(Severity × 2) + Blast Radius + Frequency of Change`
> Range: 4–20. Score ≥ 15 = **Critical**, 10–14 = **High**, 5–9 = **Medium**, < 5 = **Low**

---

### D1: Language & Runtime Currency

> **What this dimension measures:** Whether the codebase is running on a supported, up-to-date language and runtime version. Flags end-of-life (EOL) runtimes that no longer receive security patches, deprecated language constructs that signal stagnation, disabled type-safety features that allow bugs to hide until runtime, and legacy error-handling idioms that predate structured exception handling. A low score here means every other dimension is assessed on an unsupported foundation.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- `[file:line]`: [specific finding — e.g., EOL runtime declared]
- `[file:line]`: [specific finding — e.g., deprecated language construct]
- `[file:line]`: [specific finding — e.g., type safety disabled]
- [Positive findings, if any]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D2: Architecture & Modularity

> **What this dimension measures:** Whether the codebase is organised into coherent, independently understandable layers and modules. Assesses separation of concerns between presentation, business logic, and data access; the presence of god classes or monolithic files that do too much; use of interfaces and abstractions that allow components to be swapped or tested in isolation; and circular dependencies that make the codebase difficult to reason about. Poor architecture multiplies the cost of every other kind of change.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Layering assessment — is there separation between presentation, business logic, and data access?]
- [God class / large module findings with file names and LOC]
- [Interface / abstraction usage — or absence]
- [Design pattern usage — or absence]
- [Circular dependency findings, if any]
- [Positive findings, if any]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D3: Code Quality & Maintainability

> **What this dimension measures:** The day-to-day readability and changeability of the code itself. Covers cyclomatic complexity (how many logical paths exist in a single function), method and class length, copy-paste duplication that forces the same fix to be applied in multiple places, naming conventions that aid or impede comprehension, dead code that misleads readers, magic numbers that require decoding, and comment quality. High debt here slows every developer on every sprint.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

**Code Duplication:**
- [List duplicated patterns with file references]

**Naming Inconsistencies:**
- [List specific naming issues with examples]

**Dead Code:**
- `[file]`: [description of unused code]

**Comment Quality:**
- [Assessment of comment quality — decorative, outdated, missing, or useful]

**Cyclomatic Complexity:**
- [Flag any method/function with complexity > 10 as moderate debt, > 20 as severe]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D4: Performance & Scalability

> **What this dimension measures:** Whether the codebase will hold up under real-world load and data volumes. Looks for the absence of asynchronous or concurrent patterns where the runtime supports them (causing UI freezes or thread starvation), N+1 query patterns that make database calls inside loops, unbounded queries with no pagination or limit, inefficient string operations in hot paths, missing caching for repeated identical calls, and blocking I/O on main threads. Debt here often only becomes visible in production under load.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Async/concurrent pattern usage — or absence where the runtime supports it]
- [N+1 query patterns — database calls inside loops]
- [Unbounded queries — no LIMIT, filter, or pagination]
- [String operation inefficiencies in loops]
- [Caching — present or absent]
- [Connection/resource management findings]
- [Positive findings, if any]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D5: Dependency Management

> **What this dimension measures:** The health and hygiene of the codebase's external dependencies. Identifies packages that are outdated (missing bug fixes and performance improvements), packages with known CVEs (active security vulnerabilities), abandoned packages with no active maintainer, binaries committed directly to the repository instead of managed via a package manager, unpinned version ranges that can silently introduce breaking changes on the next install, and licence compliance risks. Unmaintained dependencies are a slow-burning security and stability risk.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Outdated packages with specific version gaps]
- [Packages with known CVEs]
- [Abandoned packages — no updates in 3+ years]
- [Unused packages that are still declared]
- [Unpinned / floating version ranges]
- [Vendored / committed binaries, if any]
- [Positive findings, if any]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D6: Testing & Testability

> **What this dimension measures:** Both the presence and quality of automated tests, and the degree to which the codebase's design allows units to be tested in isolation. Assesses test coverage estimates, whether tests assert meaningful behaviour or simply achieve line coverage, the existence of integration and end-to-end tests, whether concrete dependencies (databases, file systems, external services) can be replaced with test doubles, and architectural factors — such as missing interfaces or tightly coupled dependencies — that make testing structurally impossible without refactoring first.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Test project existence — yes/no, and which frameworks]
- [Estimated test coverage percentage]
- [Testability of the design — can units be tested in isolation?]
- [Specific architectural blockers to testability — e.g., no interfaces, hardwired dependencies]
- [Estimated volume of untested business logic]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D7: Data Access Patterns

> **What this dimension measures:** How safely and maintainably the codebase interacts with its data store. Specifically looks for SQL or query injection risk from string concatenation, the presence or absence of an ORM or query-builder abstraction, whether parameterised queries are used consistently, transaction management across multi-step write operations, connection pooling and resource management, whether schema migrations are versioned and automated, and whether data access code is correctly separated from business logic and UI layers.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

**Injection-Vulnerable SQL (string concatenation):**
- `[file:line]`: `[code snippet or description of pattern]`
- `[file:line]`: `[code snippet or description of pattern]`

**Parameterized queries (positive findings):**
- `[file:line]`: [correct pattern noted]

**Other findings:**
- [Connection string management issues]
- [Transaction management gaps]
- [ORM / abstraction gaps]
- [Schema migration tooling — present or absent]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D8: Error Handling & Logging

> **What this dimension measures:** Whether the codebase fails loudly and informatively, or silently and invisibly. Looks for empty or no-op catch/except blocks that swallow exceptions without any record, overly broad error handlers that catch every possible exception rather than specific types, the absence of a structured logging framework, lack of log-level differentiation (DEBUG vs. INFO vs. ERROR), missing correlation IDs that prevent tracing a request through log entries, and error messages that expose internal stack traces or schema details to end users.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

**Silent exception swallowing (empty / no-op catch blocks):**
- `[file:line]`: [description]
- `[file:line]`: [description]

**Generic error messages:**
- `[file:line]`: [description]

**Logging:**
- [Logging framework in use — or absent]
- [Log levels in use — or absent]
- [Correlation ID usage — or absent]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D9: Security

> **What this dimension measures:** The presence of vulnerabilities that could allow an attacker to compromise data, authentication, or the host system. Covers injection vulnerabilities (SQL, command, template, LDAP), plaintext or weakly hashed credential storage, missing or bypassable authentication and authorisation checks, secrets and API keys committed to source control or written to logs, input validation gaps that allow malformed data into the system, insecure transport (HTTP instead of HTTPS), and use of deprecated or broken cryptographic algorithms. Security findings are always priority-elevated regardless of change frequency.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

**Injection Vulnerabilities (Critical):**
- [List all injection-vulnerable locations with file:line references]

**Credential / Secret Handling:**
- `[file:line]`: [description — e.g., plaintext password storage, hardcoded API key]

**Authentication & Authorization:**
- [Assessment of auth mechanisms — present, absent, or bypassed]

**Input Validation:**
- [Assessment of input validation — present, absent, or inconsistent]

**Other Findings:**
- [Insecure transport, deprecated crypto, exposed internals, etc.]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D10: Build, CI/CD & Deployment

> **What this dimension measures:** Whether the path from source code to running software is automated, repeatable, and safe. Assesses whether a CI pipeline exists to automatically build and test every change, whether deployments are automated or person-dependent, whether any developer can produce a clean build from a fresh checkout, whether build warnings are treated as errors or silently ignored, whether built artifacts are consistently versioned, and whether there is a documented or automated rollback mechanism for bad deployments.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [CI pipeline — present or absent (list files if present)]
- [Build scripts — present or absent]
- [Deployment automation — present or absent]
- [Artifact versioning — present or absent]
- [Build reproducibility — can any developer build from a clean checkout?]
- [Build warnings — suppressed or treated as errors]
- [Rollback mechanism — documented or absent]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D11: Concurrency & Thread Safety

> **What this dimension measures:** Whether the codebase correctly handles multiple threads, async tasks, or concurrent execution contexts sharing state. Looks for unprotected shared mutable state (global or static variables written from multiple threads without synchronisation), race conditions where correctness assumes atomic execution across non-atomic steps, deadlock risks from nested lock acquisition, thread pool starvation from blocking calls inside async contexts, and long-running operations executing on a UI or main thread that will freeze the application for users.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Shared mutable state assessment — global/static variables written from multiple execution contexts]
- [Async pattern usage — correct or problematic]
- [Thread pool / executor usage and risk]
- [UI thread violations — long-running operations on the main thread]
- [Positive findings, if any]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D12: Interoperability & Integration

> **What this dimension measures:** How safely and maintainably the codebase communicates with external systems, services, and APIs. Looks for undocumented third-party API dependencies with no versioning contract, the absence of circuit-breaker or retry logic so that external failures propagate unchecked, hardcoded integration endpoints (URLs, hostnames, ports) in source files, tight coupling to specific external services with no abstraction layer, use of legacy integration protocols (SOAP, XML-RPC, COM), and the absence of contract tests to verify external API compatibility.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [External API / service dependencies — documented or undocumented]
- [Hardcoded integration endpoints — URLs, ports, hostnames in source]
- [Circuit breaker / retry logic — present or absent]
- [Legacy protocol usage — SOAP, XML-RPC, COM, etc.]
- [Native / system library interop — P/Invoke, JNI, ctypes, FFI, etc.]
- [Positive findings, if any]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D13: Configuration & Secrets Management

> **What this dimension measures:** Whether application configuration is centralised, environment-aware, and free of embedded secrets. Looks for the same configuration value duplicated across multiple files (making changes error-prone), the absence of environment separation so the same config is used in development and production, secrets or credentials committed to source control, feature toggles managed as code changes rather than configuration, hard dependencies on machine-specific paths or registry keys, and the absence of a secrets rotation mechanism so credentials are static and long-lived.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Config value duplication — same value repeated across N files]
- [Hardcoded paths / environment assumptions in source]
- [Secrets committed to source control — list file:line, replace values with `[REDACTED]`]
- [Environment separation — dev/staging/production config variants present or absent]
- [Secrets rotation mechanism — present or absent]
- [Unused configuration entries]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D14: Observability & Diagnostics

> **What this dimension measures:** Whether the running application produces enough signal to understand its health, performance, and failure modes without attaching a debugger. Assesses the presence of application performance monitoring (APM) integration, metrics and counters emitted for operational dashboards, health check endpoints, an alerting posture that detects problems proactively rather than waiting for user reports, distributed tracing that allows requests to be followed across service boundaries, and whether baseline performance data exists to detect regressions.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [APM integration — present or absent]
- [Metrics / counters — present or absent]
- [Health check endpoints — present or absent (note if not applicable for desktop/batch apps)]
- [Alerting posture — proactive monitoring or reactive (outages found via user reports)]
- [Distributed tracing — present or absent]
- [Logging configuration found but not invoked — if applicable]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D15: Data Integrity & Ownership

> **What this dimension measures:** Whether the data store is structured to prevent corruption and preserve a reliable history. Looks for business logic embedded in database triggers or stored procedures (which is invisible to application-layer tests), hard-delete patterns with no audit trail, missing referential integrity constraints compensated by fragile application-layer checks, schema migrations managed informally rather than via a versioned tool, unclear data ownership across modules, and column type mismatches where numeric or boolean data is stored as strings.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Primary key constraints — present or absent]
- [Foreign key / referential integrity constraints — present or absent]
- [Column type appropriateness — numeric data in string columns, etc.]
- [Transaction management — multi-step operations wrapped atomically or not]
- [Hard delete vs. soft delete / audit trail patterns]
- [Schema migration tooling — present or absent]
- [Business logic in stored procedures or triggers — list if found]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D16: Documentation & Knowledge Distribution

> **What this dimension measures:** Whether the knowledge needed to understand, operate, and change the system is written down and distributed across the team — or locked in one person's head. Assesses the quality of the README, the presence of Architecture Decision Records (ADRs) that explain why key choices were made, inline documentation on public APIs, unresolved TODO/FIXME/HACK comments that signal acknowledged but deferred problems, bus factor (how many modules only one person understands), and the presence of an onboarding guide for new developers.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [README — present / absent / quality assessment]
- [Architecture Decision Records (ADRs) — present or absent]
- [Inline documentation — doc comments on public APIs, or absent]
- [Unresolved TODO / FIXME / HACK comments — list locations]
- [Bus factor — how many modules are understood by only one person]
- [Onboarding guide — present or absent]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

### D17: Developer Experience

> **What this dimension measures:** How much friction a developer encounters when cloning, building, running, and modifying the codebase on their own machine. Looks for clean build time (flagged if over 5 minutes), machine-specific paths or assumptions baked into project files, requirements for a specific IDE version to open or build the project, orphaned modules and empty stub files that clutter the solution, the presence and enforcement of linting and formatting tools, and the existence of a setup guide or CONTRIBUTING document that a new team member can follow independently.

**Summary:** [Overall summary of what was found for this dimension.]

**Evidence:**

- [Build time — estimated clean build duration; flag if > 5 minutes]
- [Machine-specific paths or environment assumptions in project files]
- [Toolchain version dependency — specific IDE or tool version required]
- [Orphaned modules, broken references, empty stub files]
- [Linting / formatting enforcement — configured and active, or absent]
- [Setup guide / CONTRIBUTING.md — present or absent]

| Metric | Score |
|--------|-------|
| Severity | `[ ]` |
| Effort | `[ ]` |
| Frequency of Change | `[ ]` |
| Blast Radius | `[ ]` |
| **Priority Score** | **`[ ]` ([Critical / High / Medium / Low])** |

---

## 4. Master Scoring Matrix

| # | Dimension | Key Findings Summary | Severity (1–5) | Effort (1–5) | Frequency of Change (1–5) | Blast Radius (1–5) | Priority Score |
|---|-----------|----------------------|:-:|:-:|:-:|:-:|:-:|
| 1 | Language & Runtime Currency | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 2 | Architecture & Modularity | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 3 | Code Quality & Maintainability | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 4 | Performance & Scalability | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 5 | Dependency Management | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 6 | Testing & Testability | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 7 | Data Access Patterns | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 8 | Error Handling & Logging | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 9 | Security | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 10 | Build, CI/CD & Deployment | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 11 | Concurrency & Thread Safety | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 12 | Interoperability & Integration | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 13 | Configuration & Secrets | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 14 | Observability & Diagnostics | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 15 | Data Integrity & Ownership | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 16 | Documentation & Knowledge | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |
| 17 | Developer Experience | `[ summary ]` | `[ ]` | `[ ]` | `[ ]` | `[ ]` | **`[ ]`** |

> **Priority Score** = `(Severity × 2) + Blast Radius + Frequency of Change`
> Range: 4–20. Score ≥ 15 = **Critical**, 10–14 = **High**, 5–9 = **Medium**, < 5 = **Low**

### Score Distribution

| Rating | Count | Dimensions |
|--------|-------|------------|
| **Critical (≥ 15)** | `[ ]` | `[ list D# ]` |
| **High (10–14)** | `[ ]` | `[ list D# ]` |
| **Medium (5–9)** | `[ ]` | `[ list D# ]` |
| **Low (< 5)** | `[ ]` | `[ list D# ]` |

---

## 5. Top 10 Findings

| Rank | Finding | Dimension | Evidence | Business Risk | Recommended Action | Est. Effort |
|------|---------|-----------|----------|---------------|-------------------|:-----------:|
| 1 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 2 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 3 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 4 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 5 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 6 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 7 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 8 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 9 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |
| 10 | **[One-sentence description]** | `D[#]` | `[file:line or pattern]` | [What happens if unaddressed] | [Concrete, actionable remediation step] | **[S/M/L/XL]** |

> **Ranking rules:** Base ranking on Priority Score. Security findings scoring ≥ 12 are always elevated to the top of their priority band.
> **Effort key:** S = days | M = weeks | L = 1–2 months | XL = quarter or more

---

## 6. Remediation Roadmap

### Horizon 1 — Immediate (0–3 months)

These items address security vulnerabilities, data-loss risks, build-breaking issues, and any Critical/High item with Effort ≤ 2. They should require minimal architectural changes and be doable within the existing structure.

| # | Finding / Action | Source Dimension | Effort | Prerequisite |
|---|-----------------|-----------------|--------|--------------|
| 1 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | None |
| 2 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 3 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | None |
| 4 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 5 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | None |

**Sequencing rationale:** [Explain the recommended order of actions within this horizon and any key dependency chains.]

### Horizon 2 — Near-Term (3–12 months)

These items require structural refactoring and new infrastructure. They build on Horizon 1 fixes.

| # | Finding / Action | Source Dimension | Effort | Prerequisite |
|---|-----------------|-----------------|--------|--------------|
| 6 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 7 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 8 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 9 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 10 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |

**Sequencing rationale:** [Explain the recommended order of actions within this horizon and any key dependency chains.]

**Key dependency chain:** `[e.g., Fix injection → Extract data layer → Add interfaces → Write tests → Refactor safely]`

### Horizon 3 — Long-Term (12+ months)

These items represent strategic improvements — platform modernisation, observability, full architectural transformation, and low-severity high-effort items.

| # | Finding / Action | Source Dimension | Effort | Prerequisite |
|---|-----------------|-----------------|--------|--------------|
| 11 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 12 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 13 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 14 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |
| 15 | **[Action description]** | `D[#]` | `[S/M/L/XL]` | `[#N]` |

**Sequencing rationale:** [Explain the recommended order of actions within this horizon and any key dependency chains.]

---

## 7. Appendix: Raw Metrics & Inaccessible Files

### A. Raw Metrics

| Metric | Value |
|--------|-------|
| Total source files | `[ ]` |
| Generated / auto-authored files | `[ ]` |
| User-authored source files | `[ ]` |
| Total LOC (all files) | `[ ]` |
| Estimated user-authored LOC | `[ ]` |
| Projects / modules | `[ ]` |
| Target runtime / framework | `[ ]` |
| Package dependencies | `[ ]` |
| Test projects | `[ ]` |
| Known injection locations | `[ ]` |
| Empty / no-op catch blocks | `[ ]` |
| Total catch / error handler blocks | `[ ]` |
| Config value duplications | `[ ]` |
| Dead / empty classes or files | `[ ]` |
| Interfaces / abstractions defined | `[ ]` |
| Async methods / functions | `[ ]` |
| Type-safe files (e.g. strict mode on) | `[ ]` |
| CI/CD pipelines | `[ ]` |

### B. File Inventory

**[Project / Module name] — User Code:**

| File | LOC | Primary Responsibility |
|------|-----|----------------------|
| `[path/to/file]` | `[N]` | `[description]` |

[Repeat per project / module. Mark generated / designer / auto-generated files separately.]

### C. Inaccessible Files

[List any files that could not be read during the assessment, along with the reason. If none, state: "No files were inaccessible during this assessment."]

### D. Database Schema (if applicable)

[Paste or describe the database schema as inferred from migration files, ORM models, or DDL scripts. Use a fenced code block for DDL. Note any anomalies inline.]

```sql
-- [Table name]
CREATE TABLE [table_name] (
    [column] [TYPE],
    -- NOTE: [any anomaly — wrong type, missing constraint, etc.]
    PRIMARY KEY ([column])
);
```

**Notable schema issues:**
- [Issue 1 — e.g., no foreign key constraints between tables]
- [Issue 2 — e.g., numeric data stored as string type]
- [Issue 3 — e.g., plaintext sensitive data]

### E. CI/CD Pipeline Inventory (if applicable)

[List pipeline definition files found (e.g., `.github/workflows/`, `Jenkinsfile`, `azure-pipelines.yml`) and describe their current state. If none found, state: "No CI/CD configuration was found in the repository."]

---

*End of Technical Debt Assessment Report*
