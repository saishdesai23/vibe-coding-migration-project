# TDD Section Extraction Guide

Step-by-step instructions for filling in every section of `TDD_Template.md`. Work through these in order. Each entry names the section, explains what evidence to look for in the codebase, provides the shell commands to gather that evidence, and shows what values to write.

---

## Table of Contents

1. [Bulk Evidence Collection](#bulk-evidence-collection)
2. [Header Metadata](#header-metadata)
3. [§1 Executive Summary](#1-executive-summary)
4. [§2 Repository Overview](#2-repository-overview)
5. [§3 Dimension Assessments D1–D17](#3-dimension-assessments)
6. [§4 Master Scoring Matrix](#4-master-scoring-matrix)
7. [§5 Top 10 Findings](#5-top-10-findings)
8. [§6 Remediation Roadmap](#6-remediation-roadmap)
9. [§7 Appendix](#7-appendix)
10. [Cross-Section Consistency Rules](#cross-section-consistency-rules)

---

## Bulk Evidence Collection

**Run all of these commands once before starting any section.** Store the results and reference them throughout the process. This avoids duplicate scans — many dimensions need the same data.

### File Inventory & LOC (used by §2.1, §2.3, §7B, D2, D3)

```bash
# Full file listing (excluding build/vendor dirs)
find . -type f ! -path "*/.git/*" ! -path "*/node_modules/*" \
  ! -path "*/vendor/*" ! -path "*/dist/*" ! -path "*/build/*" \
  ! -path "*/__pycache__/*" ! -path "*/.next/*" | sort > /tmp/tdd_all_files.txt

# File count by extension
cat /tmp/tdd_all_files.txt | sed 's/.*\.//' | sort | uniq -c | sort -rn | head -20

# Source files with LOC (sorted largest first)
find . -type f \( -name "*.py" -o -name "*.js" -o -name "*.ts" -o -name "*.java" \
  -o -name "*.go" -o -name "*.cs" -o -name "*.rb" -o -name "*.rs" \
  -o -name "*.vb" -o -name "*.cpp" -o -name "*.c" -o -name "*.h" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" ! -path "*/vendor/*" \
  ! -path "*/dist/*" ! -path "*/build/*" ! -path "*/__pycache__/*" \
  | xargs wc -l 2>/dev/null | sort -rn > /tmp/tdd_loc.txt
head -30 /tmp/tdd_loc.txt
tail -1 /tmp/tdd_loc.txt  # total LOC

# Files exceeding 300 LOC
awk '$1 > 300 && NF==2 {print $2, $1}' /tmp/tdd_loc.txt | head -30
```

### Runtime Version (used by §2.2, D1)

```bash
cat .nvmrc .node-version .python-version .ruby-version .go-version 2>/dev/null
grep '"node"' package.json 2>/dev/null
grep 'TargetFramework' **/*.csproj 2>/dev/null
grep '^go ' go.mod 2>/dev/null
grep '^python_requires\|python =' pyproject.toml setup.cfg 2>/dev/null
grep '<java.version>\|<source>\|<release>' pom.xml 2>/dev/null
```

### Dependencies & Lock Files (used by §2.4, D5, §7A)

```bash
cat package.json 2>/dev/null
cat requirements.txt Pipfile pyproject.toml 2>/dev/null
cat go.mod 2>/dev/null
cat pom.xml build.gradle 2>/dev/null
cat Cargo.toml Gemfile 2>/dev/null
cat *.csproj **/*.csproj 2>/dev/null

# Lock file presence (positive signal)
ls package-lock.json yarn.lock pnpm-lock.yaml poetry.lock \
   Pipfile.lock go.sum Cargo.lock Gemfile.lock 2>/dev/null
```

### Database Patterns (used by §2.5, D7, D9, D15)

```bash
# DB driver / ORM detection
grep -rn "sqlite\|postgres\|mysql\|mongodb\|redis\|sqlalchemy\|sequelize\|prisma\
\|typeorm\|hibernate\|activerecord\|gorm\|knex\|mongoose\|ef.core\|dapper" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" \
  --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v node_modules | grep -v ".git" | head -20

# Connection string location
grep -rn "DATABASE_URL\|ConnectionString\|connection_string\|db_host\|DB_HOST\
\|mongodb://\|postgres://\|mysql://" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.env*" \
  --include="*.json" --include="*.yaml" --include="*.cs" \
  . 2>/dev/null | grep -v node_modules | grep -v ".git" | head -20

# SQL injection candidates
grep -rn "f\"SELECT\|f'SELECT\|\+ \"SELECT\|\+ 'SELECT\|string\.Format.*SELECT\
\|\"SELECT.*\" +\|cursor\.execute(f\|execute(\"" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" \
  --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v node_modules | grep -v ".git" | head -20

# Transaction patterns
grep -rn "BEGIN\|\.transaction\|commit\|rollback\|with session\|\.atomic()\|db\.Begin" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" \
  --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Migration tooling
find . -type d -name "migrations" -o -name "migrate" -o -name "db/migrate" 2>/dev/null | grep -v node_modules
find . -name "alembic.ini" -o -name "flyway.conf" -o -name "liquibase.properties" 2>/dev/null | grep -v node_modules
```

### Config Files (used by §2.6, D13)

```bash
find . -maxdepth 3 -type f \( \
  -name "*.env" -o -name ".env*" -o -name "*.config.js" -o -name "*.config.ts" \
  -o -name "appsettings*.json" -o -name "application*.yml" -o -name "application*.yaml" \
  -o -name "*.properties" -o -name "config.py" -o -name "settings.py" \
  -o -name "Makefile" -o -name "Dockerfile" -o -name "docker-compose*.yml" \
\) ! -path "*/node_modules/*" ! -path "*/.git/*" 2>/dev/null

# Config value duplication
grep -rh "DATABASE_URL\|API_KEY\|SECRET_KEY\|BASE_URL\|SERVICE_URL" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.json" --include="*.yaml" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | sort | uniq -d | head -20

# .env committed vs. gitignored
cat .gitignore 2>/dev/null | grep -i "\.env"
find . -name ".env" ! -path "*/.git/*" 2>/dev/null | head -5

# Environment separation
find . \( -name ".env.production" -o -name ".env.staging" -o -name ".env.development" \
  -o -name "appsettings.Production.json" -o -name "appsettings.Staging.json" \
\) 2>/dev/null | grep -v node_modules
```

### Test Files & Frameworks (used by §2.7, D6, §7A)

```bash
# Count test files
find . -type f \( \
  -name "test_*.py" -o -name "*_test.py" -o -name "*.test.js" \
  -o -name "*.spec.ts" -o -name "*.test.ts" -o -name "*.spec.js" \
  -o -name "*Test.java" -o -name "*_test.go" \
  -o -name "*Tests.cs" -o -name "*_spec.rb" \
\) ! -path "*/node_modules/*" ! -path "*/.git/*" | tee /tmp/tdd_test_files.txt | wc -l

# Count source files (non-test)
find . -type f \( -name "*.py" -o -name "*.ts" -o -name "*.js" \
  -o -name "*.java" -o -name "*.go" -o -name "*.cs" -o -name "*.rb" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" \
  ! -name "test_*" ! -name "*_test*" ! -name "*spec*" ! -name "*Test*" | wc -l

# Identify test framework
grep -rn "pytest\|unittest\|jest\|vitest\|mocha\|jasmine\|junit\|testify\
\|xunit\|nunit\|rspec\|minitest" \
  --include="*.toml" --include="*.json" --include="*.xml" --include="*.gradle" \
  . 2>/dev/null | grep -v node_modules | head -10

# Coverage config
grep -rn "coverage\|codecov\|coveralls" .github/ package.json pyproject.toml 2>/dev/null | head -5
```

### Code Quality Tooling (used by §2.8, D17)

```bash
find . -maxdepth 2 \( \
  -name ".eslintrc*" -o -name ".prettierrc*" -o -name ".flake8" \
  -o -name ".rubocop*" -o -name ".golangci*" -o -name ".editorconfig" \
  -o -name "sonar-project.properties" -o -name ".pre-commit-config.yaml" \
  -o -name ".husky" -o -name ".huskyrc*" \
\) 2>/dev/null | grep -v node_modules

# TypeScript strict mode
grep '"strict"' tsconfig.json 2>/dev/null

# Python type checking
grep -rn 'mypy\|pyright\|pytype' pyproject.toml setup.cfg tox.ini 2>/dev/null
```

### CI/CD Pipelines (used by D10, §7E)

```bash
find . -type f \( \
  -path "*/.github/workflows/*.yml" -o -path "*/.github/workflows/*.yaml" \
  -o -name "Jenkinsfile" -o -name "azure-pipelines.yml" \
  -o -name ".circleci/config.yml" -o -name ".gitlab-ci.yml" \
  -o -name "Dockerfile" -o -name "docker-compose*.yml" \
\) 2>/dev/null | grep -v node_modules

find . -maxdepth 2 \( -name "Makefile" -o -name "build.sh" -o -name "deploy.sh" \
  -o -name "justfile" \) 2>/dev/null | grep -v node_modules

# Dockerfile debt signals
grep -n "FROM.*:latest\|USER root\|ENV.*PASSWORD\|ARG.*SECRET" Dockerfile 2>/dev/null
```

### TODO/FIXME/HACK Comments (used by D3, D16)

```bash
grep -rn "TODO\|FIXME\|HACK\|XXX\|TEMP\|BUG\|KLUDGE" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" \
  --include="*.go" --include="*.cs" --include="*.rb" --include="*.cpp" --include="*.rs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -50
```

### Error Handling Patterns (used by D8)

```bash
# Empty catch blocks
grep -rn -A2 "except\b\|catch\b" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -B1 "^\s*pass$\|\{\s*\}\|{ }" | head -30

# Logging framework
grep -rn "import logging\|from logging\|winston\|pino\|log4j\|logback\
\|Microsoft\.Extensions\.Logging\|zap\|zerolog\|slog\|structlog" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v node_modules | grep -v ".git" | head -10

# Raw print usage in non-test files
grep -rn "^print(\|console\.log\|System\.out\.print\|fmt\.Print[^l]" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" --include="*.go" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -v "test_\|spec\.\|_test\." | head -20
```

### Security Patterns (used by D9, D13)

```bash
# Hardcoded credentials (redact values when reporting)
grep -rn "password\s*=\s*['\"][^'\"]\|api_key\s*=\s*['\"][^'\"]\
\|secret\s*=\s*['\"][^'\"]\|token\s*=\s*['\"][^'\"]\
\|private_key\s*=\s*['\"]" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -v "test_\|spec\.\|example\|sample\|placeholder" | head -20

# Command injection
grep -rn "subprocess\.call\|subprocess\.run\|os\.system\|exec(\|shell=True\
\|child_process\.exec\|Runtime\.exec\|cmd\.Run" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Insecure deserialization
grep -rn "pickle\.loads\|yaml\.load[^s]\|YAML\.load\|ObjectInputStream\
\|JSON\.parse.*eval" \
  --include="*.py" --include="*.js" --include="*.java" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Weak / broken crypto
grep -rn "md5\|MD5\|sha1\|SHA1\|DES\|RC4\|ECB" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -v "test_\|spec\." | head -20
```

### External API Calls (used by D12)

```bash
# HTTP client usage
grep -rn "requests\.get\|requests\.post\|fetch(\|axios\|httpx\|http\.Get\
\|RestTemplate\|HttpClient\|WebClient\|Faraday\|HTTParty" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Hardcoded endpoints
grep -rn "\"http://\|\"https://" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -v "test_\|spec\.\|# \|// " | head -20

# Retry / circuit-breaker logic
grep -rn "retry\|backoff\|circuit.breaker\|CircuitBreaker\|tenacity\|resilience4j\|Polly" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10
```

### Concurrency Patterns (used by D11)

```bash
# Global / module-level mutable state
grep -rn "^[a-zA-Z_][a-zA-Z0-9_]* = \[\|^[a-zA-Z_][a-zA-Z0-9_]* = {" \
  --include="*.py" . 2>/dev/null | grep -v ".git" | grep -v "test_" | head -20

# Thread / async patterns
grep -rn "threading\|Thread(\|goroutine\|go func\|async def\|async function\
\|Task\.Run\|Thread\.Start\|executor\.submit\|asyncio\." \
  --include="*.py" --include="*.go" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Synchronisation primitives (positive signals)
grep -rn "Lock\|Mutex\|RWMutex\|asyncio\.Lock\|synchronized\|volatile\
\|Interlocked\|semaphore" \
  --include="*.py" --include="*.go" --include="*.java" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20
```

### Observability (used by D14)

```bash
# APM / tracing / metrics libraries
grep -rn "opentelemetry\|datadog\|newrelic\|sentry\|jaeger\|zipkin\
\|prometheus\|statsd\|honeycomb\|dynatrace" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10

# Health check endpoints
grep -rn "health\|healthz\|ping\|readiness\|liveness" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10
```

### Data Integrity Patterns (used by D15)

```bash
# ORM model / schema files
find . -type f \( -name "models.py" -o -name "schema.rb" -o -name "*.entity.ts" \
  -o -name "*Entity.java" -o -name "*Model.cs" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" 2>/dev/null | head -10

# Hard-delete vs. soft-delete
grep -rn "\.delete(\|\.destroy(\|DELETE FROM\|hard.delete" \
  --include="*.py" --include="*.rb" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | grep -v "test_" | head -20

grep -rn "deleted_at\|is_deleted\|soft.delete\|paranoid\|archive" \
  --include="*.py" --include="*.rb" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10
```

---

## Header Metadata

**Fields:** System Name · Repository · Date of Assessment · Analyst · Report Version

**How to fill:**
- **System Name** — infer from `README.md` title, `package.json` `"name"`, `.csproj` `<AssemblyName>`, `pyproject.toml` `name`, or the directory name as a fallback.
- **Repository** — use the directory name or the `url` in `.git/config`.
- **Date of Assessment** — today's date in `YYYY-MM-DD`.
- **Analyst** — `AI Agent (Claude)` unless the user specifies otherwise.
- **Report Version** — always `1.0` for a first-pass assessment.

```bash
head -5 README.md 2>/dev/null
grep '"name"' package.json 2>/dev/null | head -1
grep '^name' pyproject.toml 2>/dev/null | head -1
cat .git/config 2>/dev/null | grep url | head -1
```

---

## §1 Executive Summary

**Fill this section last** — after all 17 dimension sections are complete.

**Paragraph 1 — System Overview:** What the application does, its approximate size (LOC, file count), primary technology stack, and who uses it. Draw from §2.1 and §2.2.

**Bullet list — 5 Critical Findings:** Pull the top 5 from §5 (Top 10 Findings). Rewrite each as one plain-English sentence explaining *why it is urgent to a business stakeholder*, not what the code does wrong.

**Overall posture sentence:** Assign one of: `Critical / High / Medium / Low`. Use the modal score band from §4 (the most common band across all 17 dimensions). If tied, default to the higher band.

**Recommended starting point:** One sentence naming the single most impactful first action — typically the highest-scoring D9 Security item, or the first Horizon 1 roadmap item.

---

## §2 Repository Overview

### 2.1 Solution Structure

**Use cached results from Bulk Evidence Collection → File Inventory & LOC.** No additional commands needed.

**Fields to fill:**

| Field | Where to find it |
|-------|-----------------|
| Solution / root file | Top-level build manifest: `package.json`, `.sln`, `pom.xml`, `build.gradle`, `pyproject.toml`, `go.mod`, `Cargo.toml` |
| Build toolchain | Derived from the manifest: npm/yarn/pnpm, MSBuild, Maven/Gradle, pip/poetry/uv, Go toolchain, Cargo |
| Number of projects / modules | Count distinct manifest files (excluding `node_modules`), or top-level directories containing source |
| Total source files | Non-generated source file count |
| Total LOC | `wc -l` sum across source files |
| Estimated non-generated LOC | Subtract migrations, protobuf outputs, `*.designer.cs`, `dist/` contents |

**Projects / Modules table:** One row per service or module. Runtime/Framework = the target declared in that module's manifest (e.g. `node20`, `net8.0`, `python3.12`, `go1.22`).

**EOL quick reference (last updated: 2026-03-25):**

> **Note:** This table may become stale. When assessing D1, verify current EOL dates at https://endoflife.date/ for the specific runtime. If `WebFetch` is available, check `https://endoflife.date/api/<runtime>.json` for authoritative dates.

| Runtime | EOL | Status |
|---------|-----|--------|
| Python 3.8 | Oct 2024 | ✗ EOL |
| Python 3.9 | Oct 2025 | ✗ EOL |
| Python 3.10 | Oct 2026 | ⚠ Soon |
| Python 3.11 | Oct 2027 | ✓ Supported |
| Python 3.12 | Oct 2028 | ✓ Supported |
| Python 3.13 | Oct 2029 | ✓ Current |
| Node.js 18 | Apr 2025 | ✗ EOL |
| Node.js 20 | Apr 2026 | ✗ EOL |
| Node.js 22 | Apr 2027 | ✓ LTS |
| .NET 6 | Nov 2024 | ✗ EOL |
| .NET 7 | May 2024 | ✗ EOL |
| .NET 8 | Nov 2026 | ⚠ Soon |
| .NET 9 | May 2026 | ⚠ STS (soon) |
| Go 1.21 | Feb 2025 | ✗ EOL |
| Go 1.22 | Aug 2025 | ✗ EOL |
| Go 1.23 | Feb 2026 | ✗ EOL |
| Go 1.24 | Aug 2026 | ✓ Supported |
| Java 8 | Mar 2030 (Adoptium) | ✓ Extended |
| Java 11 | Oct 2027 (Adoptium) | ✓ Extended |
| Java 17 | Sep 2029 (Adoptium) | ✓ LTS |
| Java 21 | Sep 2033 (Adoptium) | ✓ LTS |
| Ruby 3.1 | Mar 2025 | ✗ EOL |
| Ruby 3.2 | Mar 2026 | ⚠ Soon |
| Ruby 3.3 | Mar 2027 | ✓ Supported |
| Rust | rolling | ✓ Always current |

---

### 2.2 Target Runtime / Framework

**Use cached results from Bulk Evidence Collection → Runtime Version.**

One paragraph naming the runtime version, its support status (Supported / Security-Only / EOL), and its EOL date. Quote the source file where the version is declared. Flag anything EOL or within 12 months of EOL.

---

### 2.3 Files Exceeding LOC Threshold

**Use cached results from Bulk Evidence Collection → File Inventory & LOC** (the `>300 LOC` output).

Default threshold is 300 lines unless the template specifies otherwise. List each file over threshold with its line count. If none, write: *"No files exceed [N] LOC."*

---

### 2.4 Package / Dependency Inventory

**Use cached results from Bulk Evidence Collection → Dependencies & Lock Files.**

One table per module. List every direct dependency, its pinned version, and its status.

**Status values:**
- `OK` — current or within one minor version of latest
- `Outdated (current: X.Y)` — more than one minor version behind
- `EOL / Abandoned` — no release in 3+ years, or officially deprecated
- `CVE-XXXX-XXXX` — known vulnerability (requires external lookup; note the limitation if unavailable)
- `Unpinned` — declared as a range (`^`, `~`, `>=`) without a lock file

Note at the bottom whether a lock file is present — a positive hygiene signal.

---

### 2.5 Database Access Patterns

**Use cached results from Bulk Evidence Collection → Database Patterns.**

Fill each field: database engine, access pattern (raw SQL / ORM / query builder), ORM name if any, where the connection string lives, and whether injection risk was found (Yes with `file:line` / No).

---

### 2.6 Configuration Files

**Use cached results from Bulk Evidence Collection → Config Files.**

List every significant config file with a one-phrase description of its purpose.

---

### 2.7 Test Projects

**Use cached results from Bulk Evidence Collection → Test Files & Frameworks.**

Describe: frameworks used, approximate test file count, and rough coverage estimate if a coverage config is found. If zero test files exist, write verbatim: *"No automated test infrastructure was found. There is zero test coverage."*

---

### 2.8 Code Quality Tooling

**Use cached results from Bulk Evidence Collection → Code Quality Tooling.**

List each tool found and whether it is enforced in CI. If none found, state that explicitly.

---

## §3 Dimension Assessments

Every dimension has the same three-part structure:
1. **Summary** — 2–4 sentences synthesising the overall state of this dimension
2. **Evidence** — concrete bullets with `file:line` references wherever possible
3. **Scoring table** — four metrics, each 1–5, plus the computed Priority Score

**Scoring formula:** `Priority Score = (Severity × 2) + Blast Radius + Frequency of Change`
Range: 4–20 · ≥15 = Critical · 10–14 = High · 5–9 = Medium · <5 = Low

**Metric definitions:**
| Metric | 1 | 3 | 5 |
|--------|---|---|---|
| **Severity** | Cosmetic / no real impact | Noticeable risk, not yet exploited | Active exploit risk or data loss |
| **Effort** | Hours | Weeks | Quarter+ *(not in formula — for roadmap planning only)* |
| **Frequency of Change** | Area is never touched | Modified occasionally | Changes every sprint |
| **Blast Radius** | Isolated module | Affects one layer | Entire system |

---

### D1: Language & Runtime Currency

**What to look for:**
- Runtime version from §2.2 — EOL, near-EOL, or current?
- Deprecated language constructs in active use
- Type safety disabled or absent (no strict mode, no type hints, no `@Override`)
- Old error-handling idioms (bare `except:`, `catch (Exception e) {}`)

```bash
# Type safety signals
grep -rn "# type: ignore\|@ts-ignore\|@ts-nocheck\|#pragma warning disable" \
  --include="*.py" --include="*.ts" --include="*.cs" \
  . 2>/dev/null | grep -v node_modules | grep -v ".git" | head -20

cat tsconfig.json 2>/dev/null | grep -A5 '"strict"'

# Python 2 remnants in a Python 3 repo
grep -rn "^print " --include="*.py" . 2>/dev/null | grep -v "#" | grep -v ".git" | head -10
```

**Severity guide:** EOL runtime → 4–5. Near-EOL → 3. Type safety disabled → 3. All current → 1.

---

### D2: Architecture & Modularity

**What to look for:**
- Separation between presentation (routes/views), business logic (services/domain), and data access (repos/DAOs)
- God classes: single files >500 lines with mixed responsibilities
- Use of interfaces / abstractions vs. hardwired concrete dependencies
- Circular imports
- Design patterns present or absent

```bash
# Large files (god class candidates)
find . -type f \( -name "*.py" -o -name "*.ts" -o -name "*.java" \
  -o -name "*.go" -o -name "*.cs" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" \
  | xargs wc -l 2>/dev/null | sort -rn | head -15

# Layer directory naming
find . -type d \( -name "services" -o -name "domain" -o -name "repositories" \
  -o -name "controllers" -o -name "handlers" -o -name "usecases" \
  -o -name "middleware" -o -name "models" \) \
  2>/dev/null | grep -v node_modules | grep -v ".git"

# Python relative imports (circular risk indicator)
grep -rn "^from \. import\|^from \.\." --include="*.py" \
  . 2>/dev/null | grep -v ".git" | head -20
```

**Severity guide:** No layering at all → 4–5. Leaky layers (DB in routes) → 3. God class >1000 lines → 3. Clean architecture → 1.

---

### D3: Code Quality & Maintainability

**What to look for:**
- Long functions (>50 lines = moderate proxy for high cyclomatic complexity; >100 lines = severe)
- Copy-paste duplication across files
- Naming issues (mixed conventions, single-letter variables outside loops)
- Dead code (unreachable branches, commented-out blocks, unused functions)
- Magic numbers (hardcoded numeric constants without named variables)
- Comment quality (decorative comments repeating the code vs. explaining intent)

```bash
# TODO / FIXME / HACK comments
grep -rn "TODO\|FIXME\|HACK\|XXX\|TEMP\|BUG\|KLUDGE" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" \
  --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -40

# Magic numbers
grep -rn "[^a-zA-Z0-9_]\(86400\|3600\|1000\|255\|1024\|8080\|3000\|5432\|3306\|27017\)" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" --include="*.go" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20
```

**Evidence sub-sections to populate:** Code Duplication · Naming Inconsistencies · Dead Code · Comment Quality · Cyclomatic Complexity.

---

### D4: Performance & Scalability

**What to look for:**
- N+1 queries: a DB call inside a `for`/`while` loop
- Unbounded queries: `SELECT *` or `findAll()` with no `LIMIT` on potentially large tables
- Missing async where the framework supports it (synchronous I/O in an async codebase)
- String concatenation in hot loops (use `join()` or `StringBuilder`)
- Missing caching for repeated identical calls
- No pagination on list endpoints

```bash
# Unbounded queries
grep -rn "SELECT \*\|\.findAll()\|\.all()\b\|\.find()\b" \
  --include="*.py" --include="*.rb" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Sync I/O in async context
grep -rn "time\.Sleep\|Thread\.Sleep\|sleep(" \
  --include="*.go" --include="*.cs" --include="*.py" --include="*.js" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | grep -v "test_" | head -15
```

---

### D5: Dependency Management

**What to look for:**
- Outdated packages (major or multiple minor versions behind current)
- Unpinned version ranges (`^`, `~`, `>=`) without a lock file
- Abandoned packages (no release in 3+ years)
- Packages with known CVEs
- Binaries committed directly to the repo

```bash
# Unpinned ranges in requirements.txt
grep -v "^#\|^$\|==" requirements.txt 2>/dev/null | head -20

# Vendored binaries
find . -type f \( -name "*.exe" -o -name "*.dll" -o -name "*.jar" \
  -o -name "*.so" -o -name "*.dylib" \) \
  ! -path "*/.git/*" 2>/dev/null | head -15
```

**Note on CVEs:** Without `npm audit`, `pip-audit`, `trivy`, or `govulncheck`, CVEs cannot be confirmed from source alone. Note this limitation and flag very outdated packages as probable CVE candidates.

---

### D6: Testing & Testability

**What to look for:**
- Test file count vs. source file count (rough coverage proxy — aim for >20%)
- Testability of the design: can units be tested in isolation?
- Hardwired concrete dependencies blocking injection of test doubles
- Whether tests assert meaningful behaviour or just achieve line execution
- Integration / E2E test presence

```bash
SOURCE=$(find . -type f \( -name "*.py" -o -name "*.ts" -o -name "*.js" \
  -o -name "*.java" -o -name "*.go" -o -name "*.cs" -o -name "*.rb" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" \
  ! -name "test_*" ! -name "*_test*" ! -name "*spec*" ! -name "*Test*" | wc -l)
TESTS=$(find . -type f \( -name "test_*.py" -o -name "*_test.py" \
  -o -name "*.test.js" -o -name "*.spec.ts" -o -name "*Test.java" \
  -o -name "*_test.go" -o -name "*Tests.cs" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" | wc -l)
echo "Source: $SOURCE | Tests: $TESTS"

# Coverage config
grep -rn "coverage\|codecov\|coveralls" .github/ package.json pyproject.toml 2>/dev/null | head -5
```

---

### D7: Data Access Patterns

**What to look for:**
- String-concatenated SQL (injection risk) — already found in §2.5
- Parameterised queries (positive finding to note)
- Transaction handling: multi-step writes wrapped atomically?
- Connection pooling configuration
- Schema migration tooling presence

```bash
# Transaction usage
grep -rn "BEGIN\|\.transaction\|commit\|rollback\|with session\|\.atomic()\|db\.Begin" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" \
  --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Migration tooling
find . -type d -name "migrations" -o -name "migrate" -o -name "db/migrate" \
  2>/dev/null | grep -v node_modules
find . -name "alembic.ini" -o -name "flyway.conf" -o -name "liquibase.properties" \
  2>/dev/null | grep -v node_modules
```

**Evidence sub-sections:** Injection-Vulnerable SQL (Critical) · Parameterized queries (positive) · Connection string management · Transaction management gaps · ORM/abstraction gaps · Schema migration tooling.

---

### D8: Error Handling & Logging

**What to look for:**
- Empty / no-op catch blocks that silently swallow exceptions
- Overly broad handlers (`except Exception`, `catch (Exception e)`) without re-throw
- `print()` / `console.log()` used for error reporting instead of a structured logger
- No log-level differentiation
- Missing correlation / request IDs
- Stack traces or schema details leaked to end users

```bash
# Empty catch blocks
grep -rn -A2 "except\b\|catch\b" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -B1 "^\s*pass$\|\{\s*\}\|{ }" | head -30

# Logging framework detection
grep -rn "import logging\|from logging\|winston\|pino\|log4j\|logback\
\|Microsoft\.Extensions\.Logging\|zap\|zerolog\|slog\|structlog" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v node_modules | grep -v ".git" | head -10

# Raw print usage in non-test files
grep -rn "^print(\|console\.log\|System\.out\.print\|fmt\.Print[^l]" \
  --include="*.py" --include="*.js" --include="*.ts" --include="*.java" --include="*.go" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -v "test_\|spec\.\|_test\." | head -20
```

**Evidence sub-sections:** Silent exception swallowing · Generic error messages · Logging framework · Log levels · Correlation ID usage.

---

### D9: Security

**This dimension is always elevated.** Security findings scoring ≥12 in Priority Score are placed at the top of their band in §5, regardless of other dimension scores.

Apply **Severity 5** to any confirmed injection vulnerability or committed credential.

**Use cached results from Bulk Evidence Collection → Security Patterns and → Database Patterns (injection candidates).**

#### Context-Aware Filtering (CRITICAL)

Grep output for security patterns produces many false positives. Before scoring any finding as Severity ≥ 4, **you must read 3–5 lines of surrounding context from the actual file** to confirm the finding is real. Apply these exclusion rules:

| Pattern | Common False Positives to Exclude |
|---|---|
| `password =` | Test fixtures (`test_*.py`, `*_spec.*`), `.env.example` with placeholder values, config templates with empty strings, documentation/comments |
| `md5` / `sha1` | Variable names (`md5_hash_column`), file checksum verification (non-security use), comments explaining why MD5 was replaced |
| `exec(` | Python's `exec()` in non-user-input contexts, SQL `.execute()` with parameterised queries, test setup code |
| `subprocess.run` | Build scripts, development tooling, CLI wrappers with hardcoded commands (no user input) |
| `SELECT *` | SQL in comments, documentation strings, migration descriptions, ORM-generated queries |
| `pickle.loads` | Test fixtures loading known-safe test data, internal cache deserialization with no user input path |

**Rule:** If grep output matches a pattern but the surrounding context shows it's in a test file, comment, documentation, or uses safe parameterisation — **do not flag it**. Note it as a "reviewed and cleared" item instead.

**Evidence sub-sections:** Injection Vulnerabilities (Critical) · Credential / Secret Handling (always redact values) · Authentication & Authorization · Input Validation · Other Findings (transport, crypto, exposed internals).

---

### D10: Build, CI/CD & Deployment

```bash
# CI/CD pipeline files
find . -type f \( \
  -path "*/.github/workflows/*.yml" -o -path "*/.github/workflows/*.yaml" \
  -o -name "Jenkinsfile" -o -name "azure-pipelines.yml" \
  -o -name ".circleci/config.yml" -o -name ".gitlab-ci.yml" \
  -o -name "Dockerfile" -o -name "docker-compose*.yml" \
\) 2>/dev/null | grep -v node_modules

# Build scripts
find . -maxdepth 2 \( -name "Makefile" -o -name "build.sh" -o -name "deploy.sh" \
  -o -name "justfile" \) 2>/dev/null | grep -v node_modules

# Dockerfile debt signals
grep -n "FROM.*:latest\|USER root\|ENV.*PASSWORD\|ARG.*SECRET" Dockerfile 2>/dev/null
```

**Evidence bullets:** CI pipeline (present / absent, list files) · Build scripts · Deployment automation · Artifact versioning · Build reproducibility (lock files? floating Docker tags?) · Build warnings treated as errors? · Rollback mechanism documented?

---

### D11: Concurrency & Thread Safety

```bash
# Global / module-level mutable state
grep -rn "^[a-zA-Z_][a-zA-Z0-9_]* = \[\|^[a-zA-Z_][a-zA-Z0-9_]* = {" \
  --include="*.py" . 2>/dev/null | grep -v ".git" | grep -v "test_" | head -20

# Thread / async patterns
grep -rn "threading\|Thread(\|goroutine\|go func\|async def\|async function\
\|Task\.Run\|Thread\.Start\|executor\.submit\|asyncio\." \
  --include="*.py" --include="*.go" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Synchronisation primitives (positive signals)
grep -rn "Lock\|Mutex\|RWMutex\|asyncio\.Lock\|synchronized\|volatile\
\|Interlocked\|semaphore" \
  --include="*.py" --include="*.go" --include="*.java" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20
```

If the application is single-threaded by design (simple script, batch job), state that explicitly and assign Severity 1.

---

### D12: Interoperability & Integration

```bash
# External HTTP calls
grep -rn "requests\.get\|requests\.post\|fetch(\|axios\|httpx\|http\.Get\
\|RestTemplate\|HttpClient\|WebClient\|Faraday\|HTTParty" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Hardcoded endpoints
grep -rn "\"http://\|\"https://" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" --include="*.rb" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules \
  | grep -v "test_\|spec\.\|# \|// " | head -20

# Retry / circuit-breaker logic (positive signals)
grep -rn "retry\|backoff\|circuit.breaker\|CircuitBreaker\|tenacity\|resilience4j\|Polly" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10
```

**Evidence bullets:** External API dependencies · Hardcoded endpoints · Circuit-breaker / retry logic · Legacy protocols (SOAP, XML-RPC, COM) · Native interop (P/Invoke, JNI, ctypes, FFI).

---

### D13: Configuration & Secrets Management

```bash
# Config value duplication
grep -rh "DATABASE_URL\|API_KEY\|SECRET_KEY\|BASE_URL\|SERVICE_URL" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.json" --include="*.yaml" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | sort | uniq -d | head -20

# Environment separation
find . \( -name ".env.production" -o -name ".env.staging" -o -name ".env.development" \
  -o -name "appsettings.Production.json" -o -name "appsettings.Staging.json" \
\) 2>/dev/null | grep -v node_modules

# .env files committed vs. gitignored
cat .gitignore 2>/dev/null | grep -i "\.env"
find . -name ".env" ! -path "*/.git/*" 2>/dev/null | head -5
```

**When reporting secrets found in source control, always redact the actual value: write `[REDACTED]`.**

---

### D14: Observability & Diagnostics

```bash
# APM / tracing / metrics libraries
grep -rn "opentelemetry\|datadog\|newrelic\|sentry\|jaeger\|zipkin\
\|prometheus\|statsd\|honeycomb\|dynatrace" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10

# Health check endpoints
grep -rn "health\|healthz\|ping\|readiness\|liveness" \
  --include="*.py" --include="*.js" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10
```

If the application is a desktop app, CLI tool, or batch job where health endpoints are not applicable, note that explicitly rather than flagging them absent.

---

### D15: Data Integrity & Ownership

```bash
# ORM model / schema files
find . -type f \( -name "models.py" -o -name "schema.rb" -o -name "*.entity.ts" \
  -o -name "*Entity.java" -o -name "*Model.cs" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" 2>/dev/null | head -10

# Migration files
find . \( -type d -name "migrations" -o -type d -name "db/migrate" \) \
  2>/dev/null | grep -v node_modules

# Hard-delete vs. soft-delete
grep -rn "\.delete(\|\.destroy(\|DELETE FROM\|hard.delete" \
  --include="*.py" --include="*.rb" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | grep -v "test_" | head -20

grep -rn "deleted_at\|is_deleted\|soft.delete\|paranoid\|archive" \
  --include="*.py" --include="*.rb" --include="*.ts" \
  --include="*.java" --include="*.go" --include="*.cs" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -10
```

**Evidence bullets:** Primary key constraints · Foreign key / referential integrity · Column type appropriateness · Transaction management · Hard vs. soft delete · Schema migration tooling · Business logic in stored procedures or triggers.

---

### D16: Documentation & Knowledge

```bash
# README length and quality
wc -l README.md 2>/dev/null || echo "No README.md found"
head -60 README.md 2>/dev/null

# ADRs
find . -type d \( -name "adr" -o -name "decisions" \) 2>/dev/null | grep -v node_modules
find . -name "ADR-*.md" -o -name "*.adr.md" 2>/dev/null | grep -v node_modules

# Inline doc comments
grep -c '"""' $(find . -name "*.py" ! -path "*/node_modules/*" \
  ! -path "*/.git/*" 2>/dev/null) 2>/dev/null | awk -F: '{s+=$2} END{print s, "docstrings"}'

# Onboarding / contributing guides
find . -maxdepth 2 \( -name "CONTRIBUTING.md" -o -name "ONBOARDING.md" \
  -o -name "DEVELOPMENT.md" -o -name "docs/setup.md" \) 2>/dev/null | grep -v node_modules
```

**Evidence bullets:** README quality (present/absent/quality assessment) · ADRs (present/absent) · Inline documentation on public APIs · Unresolved TODO/FIXME/HACK comments (count from D3) · Bus factor · Onboarding guide.

---

### D17: Developer Experience

```bash
# Machine-specific paths baked in
grep -rn "/home/\|/Users/\|C:\\\\Users\\\\" \
  --include="*.json" --include="*.yaml" --include="*.toml" \
  --include="*.properties" --include="*.env*" \
  . 2>/dev/null | grep -v ".git" | grep -v node_modules | head -20

# Pre-commit / husky hooks
find . \( -name ".pre-commit-config.yaml" -o -name ".husky" \
  -o -name ".huskyrc*" \) 2>/dev/null | grep -v node_modules

# Linting enforced in CI
grep -rn "lint\|format\|prettier\|eslint\|flake8\|rubocop\|golangci" \
  .github/workflows/*.yml .circleci/config.yml .gitlab-ci.yml \
  2>/dev/null | head -10

# Orphaned / empty files
find . -type f -empty ! -path "*/.git/*" ! -path "*/node_modules/*" \
  2>/dev/null | head -10
```

**Evidence bullets:** Build time (estimated; flag if >5 minutes) · Machine-specific paths · Toolchain version lock-in · Orphaned / empty stub files · Linting enforcement (configured and active, or absent) · Setup guide / CONTRIBUTING.md.

---

## §4 Master Scoring Matrix

**Fill after all 17 dimension sections are complete.**

Copy the four scores from each dimension's scoring table. Compute `Priority Score = (Severity × 2) + Blast Radius + Frequency of Change`.

**Key findings summary column:** A 5–8 word phrase of the worst finding for that dimension. e.g. `"EOL runtime, no type checking"` or `"SQL injection in 3 endpoints"`.

**Score Distribution table:** Count how many dimensions fall in each band. The four counts must sum to exactly 17.

---

## §5 Top 10 Findings

Pull the 10 highest Priority Score items from across all dimensions. For ties, use this tiebreak: D9 Security > D7 Data Access > D1 Runtime > all others by dimension number.

**Column guidance:**
| Column | What to write |
|--------|--------------|
| Finding | One **bold** sentence describing the specific issue — not the dimension name |
| Dimension | `D[#]` only |
| Evidence | Most specific `file:line` reference available, or a pattern description |
| Business Risk | What happens to the business if this is never fixed |
| Recommended Action | Imperative verb first: *"Replace all string-concatenated SQL with parameterised queries"* — not vague: *"Improve SQL safety"* |
| Est. Effort | S = days · M = weeks · L = 1–2 months · XL = quarter+ |

---

## §6 Remediation Roadmap

### Horizon 1 — Immediate (0–3 months)

Items that meet all three criteria:
1. Priority Score ≥ 12
2. Effort ≤ M (weeks)
3. No blocking prerequisite (or prerequisite also in H1)

Security fixes first. Items that unblock others before the items they unblock.

**Sequencing rationale:** 2–3 sentences explaining the order. Include the dependency chain where it exists.

### Horizon 2 — Near-Term (3–12 months)

Items that are High priority (score 10–14) with Effort L or XL, OR medium priority items that are architecturally important and build on H1 fixes.

**Key dependency chain:** Name it explicitly, e.g. `Fix injection → Extract data layer → Add interfaces → Write tests → Refactor safely`.

### Horizon 3 — Long-Term (12+ months)

Strategic modernisation, full observability build-out, full re-architecture, and low-priority / high-effort items.

---

## §7 Appendix

### A. Raw Metrics

Every row must have a numeric value. Write `0` or `N/A` only if genuinely not applicable — never leave blank.

Populate from counts already gathered during §2 and §3 analysis:

| Metric | Source |
|--------|--------|
| Total source files | §2.1 file count |
| Generated / auto-authored files | Identified during §2.1 |
| Total LOC | §2.1 wc output |
| Package dependencies | §2.4 table row count |
| Test projects | §2.7 |
| Known injection locations | D7 / D9 evidence |
| Empty / no-op catch blocks | D8 evidence count |
| Total catch / error handler blocks | D8 grep count |
| Config value duplications | D13 evidence count |
| Dead / empty classes or files | D3 evidence |
| CI/CD pipelines | D10 evidence count |
| Async methods / functions | D11 grep count |

### B. File Inventory

One table per module. List every user-authored source file with LOC and a one-phrase primary responsibility description.

```bash
find . -type f \( -name "*.py" -o -name "*.ts" -o -name "*.js" \
  -o -name "*.java" -o -name "*.go" -o -name "*.cs" -o -name "*.rb" \) \
  ! -path "*/node_modules/*" ! -path "*/.git/*" ! -path "*/vendor/*" \
  ! -path "*/__pycache__/*" | sort \
  | xargs wc -l 2>/dev/null | sort -rn | grep -v " total$" | head -80
```

Mark generated / auto-generated files separately if they exist.

### C. Inaccessible Files

List any files that could not be read, with the reason (binary, permission denied, symlink loop, etc.). If none: *"No files were inaccessible during this assessment."*

### D. Database Schema

If migration files or ORM models exist, reconstruct the schema as a DDL code block. Annotate anomalies as inline SQL comments. If no database: *"No database schema identified in this repository."*

### E. CI/CD Pipeline Inventory

List every pipeline definition file found. For each: trigger (push/PR/schedule), stages present, whether tests run, whether deployment is automated. If none: *"No CI/CD configuration was found in the repository."*

---

## Cross-Section Consistency Rules

**Verify all of these before finalising the TDD.** These are the most common sources of internal contradictions.

| # | Rule | How to Check |
|---|---|---|
| 1 | §2.4 dependency count = §7A "Package dependencies" | Count rows in §2.4 table(s), compare to §7A metric value |
| 2 | §2.7 test file count = §7A "Test projects" | Count from §2.7 matches §7A value |
| 3 | §5 Top 10 sorted by Priority Score | Each row's Priority Score ≥ next row's. Tiebreak: D9 > D7 > D1 > by D# |
| 4 | §1 "5 critical findings" = top 5 of §5 | The 5 bullets in Executive Summary must match rows 1–5 of Top 10 Findings |
| 5 | §6 H1 items: Priority ≥ 12, Effort ≤ M | Cross-check every H1 item against §4 matrix — no item should have Priority < 12 or Effort > M |
| 6 | §6 H2 items: Priority 10–14 | Cross-check every H2 item against §4 matrix |
| 7 | §4 Score Distribution sums to 17 | Critical + High + Medium + Low counts must equal exactly 17 |
| 8 | §4 Priority Score formula correct | For each D1–D17: verify `(Severity × 2) + Blast Radius + Frequency = Priority Score` |
| 9 | §7A metrics consistent with §2/§3 | Total source files (§2.1), injection locations (D7/D9), catch blocks (D8), CI/CD pipelines (D10) must all match |
| 10 | §1 overall posture matches §4 modal band | The "Critical / High / Medium / Low" rating in §1 must match the most frequent band in §4 Score Distribution |

**If any rule fails, fix the inconsistency before writing the final output.**
