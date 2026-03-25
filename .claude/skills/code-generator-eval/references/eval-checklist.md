# Eval Checklist — Per-Layer Evidence Guide

Use this checklist during Step 4 (Gather Evidence) of the code-generator-eval skill.
For each DD layer, record the status of every item as: Present | Partial | Missing | Extra.

---

## How to Use

1. Open the DD and this checklist side by side.
2. For each item listed below, locate the corresponding artefact in the generated repo.
3. Mark status and record the exact file path + function/class name (or "not found").
4. Use the completed checklist as the evidence base for scoring in Step 5.

---

## Layer 1 — System Overview / Architecture

| Check | What to look for in the generated repo | Status |
|---|---|---|
| Entry point exists | `main.*`, `app.*`, `index.*`, `program.*` present and runnable | |
| Architecture matches DD | Layered structure (routes → services → repos) matches DD's recommended architecture | |
| Dependencies declared | All DD Section 1.4 dependencies present in manifest (`package.json`, `pyproject.toml`, `pom.xml`, etc.) | |
| README present | Root `README.md` with setup, run, and test instructions | |
| `.env.example` present | Environment variable template; no hard-coded secrets | |

---

## Layer 2 — Data Models

For each entity in the DD:

| Check | What to look for | Status |
|---|---|---|
| Entity file exists | One file per entity in `models/`, `model/`, `Models/`, or equivalent | |
| Field names match DD exactly | All field names from the DD are present, correctly spelled | |
| Field types correct | Types match DD's canonical type → language type mapping | |
| No extra undocumented fields | Fields not in DD are absent (or noted as Extra) | |
| Schema migrations (if DB implied) | Migration files present for relational entities | |

**Tip:** For each entity, grep for its name across the codebase:
```bash
grep -r "<EntityName>" <repo> --include="*.py" -l   # adjust extension per language
```

---

## Layer 3 — Business Logic

| Check | What to look for | Status |
|---|---|---|
| Service/domain layer exists | `services/`, `service/`, `domain/` folder present | |
| Each RULE-xx has a function | `# RULE-01`, `// RULE-01` comment + implementing function present for every rule in DD | |
| State transitions implemented | All DD state machine transitions have corresponding code paths | |
| Domain errors used | Service layer raises/returns domain errors, not HTTP errors | |
| Rule identifiers preserved | Comments in code cite the rule ID from the DD | |

**Tip:** Count RULE identifiers in the DD vs occurrences in code:
```bash
grep -r "RULE-" <repo> | wc -l
```

---

## Layer 4 — API / UI / CLI Layer

| Check | What to look for | Status |
|---|---|---|
| Router/controller layer exists | `routes/`, `routers/`, `controllers/`, `handlers/`, or `cmd/` present | |
| Each OP-xx has a handler | Every operation from DD Layer 5 has a corresponding handler function | |
| HTTP methods correct | GET/POST/PUT/PATCH/DELETE match the DD operation verbs | |
| Route paths match DD | URL paths derived from entity names match the DD spec | |
| All screens/commands present | Every DD screen (UI) or command (CLI) has a corresponding file or function | |

**Tip:** List all route/handler definitions:
```bash
# Python/FastAPI
grep -r "@router\." <repo> --include="*.py"
# TypeScript/Express
grep -r "router\." <repo> --include="*.ts"
# Go
grep -r "HandleFunc\|Handle\b" <repo> --include="*.go"
```

---

## Layer 5 — Persistence / Repository

| Check | What to look for | Status |
|---|---|---|
| Repository layer exists | `repositories/`, `repository/`, `Repositories/` folder present | |
| One repo per entity | Each entity from Layer 2 has a corresponding repository class/file | |
| All DD operations implemented | Every `OP-xx` from DD Layer 5 has a method in the repository | |
| Storage mechanism present | DB connection, ORM config, or in-memory stub present | |
| TODO stubs noted | Any `TODO(DD):` placeholders in repos are recorded as Partial | |

---

## Layer 6 — Auth & Security

| Check | What to look for | Status |
|---|---|---|
| Auth module/middleware exists | `auth/`, `middleware/`, `security/` folder present | |
| Role definitions match DD | All roles from DD access-control matrix are defined in code | |
| Guards implemented | Role-check decorators, middleware, or guards present for protected operations | |
| No hard-coded secrets | No passwords, API keys, or tokens in source files | |
| Sensitive data handling | Fields marked sensitive in DD are handled as per DD spec (hashing, encryption stub) | |

**Tip:** Scan for hard-coded secrets:
```bash
grep -rn "password\s*=\s*['\"]" <repo> --include="*.py"
grep -rn "apiKey\s*:" <repo> --include="*.ts"
```

---

## Layer 7 — Tests

| Check | What to look for | Status |
|---|---|---|
| Test folder exists | `tests/`, `test/`, `spec/`, `__tests__/` or `*_test.*` files present | |
| Unit tests present | At least one test file per DD unit test case listed in Layer 7 | |
| DD test IDs cited | Comments like `# DD Unit Test: UTC-001` present in test functions | |
| E2E / integration stubs | Integration tests or stubs present for each DD E2E journey | |
| Test runner configured | `pytest`, `vitest`, `go test`, `mvn test`, etc. runnable from repo root | |

**Tip:** Count test functions vs DD test cases:
```bash
# Python
grep -r "^def test_" <repo> --include="*.py" | wc -l
# TypeScript
grep -r "it\(\\|test\(" <repo> --include="*.test.ts" | wc -l
# Go
grep -r "^func Test" <repo> --include="*_test.go" | wc -l
```

---

## Buildability Checks (Dimension 3)

These checks support the Buildability dimension and critical gate G1.

| Check | Command / Method |
|---|---|
| Build succeeds | Run language-appropriate build: `npm run build`, `go build ./...`, `pip install -e .`, `dotnet build`, `cargo build`, `mvn compile` |
| All imports resolve | `grep -r "^import\|^from.*import\|require(" <repo>` — verify each target exists in repo or manifest |
| Dependencies declared | Compare imported third-party packages against manifest (`package.json`, `pyproject.toml`, `pom.xml`, etc.) |
| Entry point exists | Glob for `main.*`, `app.*`, `index.*`, `program.*` — verify it is referenced in manifest scripts |
| Broken imports count | For each import, confirm the referenced module exists; count failures for penalty P5 |

---

## Code Quality Checks (Dimension 4)

These checks support the Code Quality dimension.

| Check | Command / Method |
|---|---|
| Naming consistency | Spot-check 5–10 function/variable names for descriptiveness and consistency |
| Error handling | `grep -r "except\|catch\|Result\|Option" <repo>` — is it present and meaningful? |
| Dead code | `grep -r "TODO\|FIXME\|HACK\|pass$\|raise NotImplementedError" <repo>` |
| Function length | Manual review — flag functions over ~50 lines |
| Separation of concerns | Verify routes/controllers don't contain business logic; services don't contain HTTP details |

---

## Security & Configuration Checks (Dimension 5)

These checks support the Security & Configuration dimension and penalties P3/P4.

| Check | Command / Method |
|---|---|
| Hardcoded passwords | `grep -rn "password\s*=\s*['\"]" <repo>` (exclude test fixtures and .env.example) |
| Hardcoded API keys | `grep -rn "apiKey\s*[:=]\s*['\"]" <repo>` |
| Hardcoded tokens | `grep -rn "token\s*[:=]\s*['\"]" <repo>` |
| `.env.example` present | Check repo root for `.env.example` with all required env vars listed |
| No `.env` committed | Verify `.env` is in `.gitignore` and not tracked |
| Auth guards present | For each DD-protected route, verify auth middleware/decorator is applied |
| Sensitive fields hashed | Check that password/secret fields in models use hashing (bcrypt, argon2, etc.) |

---

## Evidence Record Template

Use this table to log findings per item (copy and fill in during Step 4):

```
| DD Item         | Expected                      | Found in Repo                   | Status  |
|-----------------|-------------------------------|---------------------------------|---------|
| RULE-01         | validate_username() in svc    | src/services/user_service.py:12 | Present |
| OP-03 (DELETE)  | delete_order handler          | Not found                       | Missing |
| Entity: Order   | Order class with 5 fields     | src/models/order.py (4 fields)  | Partial |
```
