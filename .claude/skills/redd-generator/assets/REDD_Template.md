# [System Name] — Reverse-Engineered Design Specification

**Repository:** `[repository-name]`
**Date of Assessment:** `[YYYY-MM-DD]`
**Analyst:** `[Name / AI Agent]`
**Report Version:** `1.0`

---

## INVENTORY

### Solution / Workspace Structure

| # | File / Module | Type |
|---|---|---|
| 1 | `[WorkspaceName]` | Solution or workspace definition file |
| 2 | `[ProjectName]/[ProjectName]` | [Target platform] [App type] project |
| 3 | `[ProjectName2]/[ProjectName2]` | [Target platform] [App type] project |

### Project [N]: [Project Name] — Source Modules

| # | Module / File | Type | Purpose |
|---|---|---|---|
| 1 | `[ModuleName]` | [Screen / Class / Module / Utility] | [One-line description] |
| 2 | `[ModuleName]` | Screen (layout definition) | UI layout for [ScreenName] |
| 3 | `[SubFolder]/[ModuleName]` | Screen (logic) | [One-line description] |

> Repeat this table for each project in the workspace.

### Configuration & Resource Files

| File | Purpose |
|---|---|
| `[config file name]` | [Connection strings, app settings, diagnostics config] |
| `[manifest or descriptor file]` | [Application manifest or deployment descriptor] |
| `[other config files]` | [Purpose] |

### Summary Counts

| Category | Count |
|---|---|
| Solutions / Workspaces | N |
| Projects | N |
| Screens / Forms | N |
| Modules / Classes (non-screen) | N |
| Resource / localisation files | N |
| Config files | N |

---

## LAYER 1 — System Architecture Document

> See [Appendix A — Layer Descriptions](#appendix-a--layer-descriptions) for guidance on what this layer covers and why it matters.

### 1.1 System Overview

[2–4 paragraphs describing what the system does, who uses it, and how it is structured at a high level. Describe each project's role. Note any incomplete or stub modules.]

### 1.2 Application Entry Point

- **Startup Object**: `[Project].[StartupScreen or EntryModule]`
- **Startup Sequence**:
  1. [First thing that happens on launch]
  2. [Second step — e.g. environment check, persistent storage initialisation]
  3. [Third step — e.g. first-run detection, conditional screen navigation]

### 1.3 Layer Separation

[Describe whether the codebase has formal layer separation (Presentation / Application / Domain / Infrastructure) or whether all concerns are co-located within screen logic modules.]

| Concern | Current Location |
|---|---|
| UI rendering | [e.g. Screen layout definitions + screen logic modules] |
| Business logic | [e.g. Inline in user action handlers] |
| Data access | [e.g. Inline storage commands in each screen module] |
| Storage schema | [e.g. Constants in a dedicated schema initialisation module] |

### 1.4 External Dependencies

| Package / Library | Version | Purpose | Portability |
|---|---|---|---|
| `[PackageName]` | [x.x.x] | [What it does] | [Low risk / [PORTABILITY: RISK]] |

**Standard library modules used**: [list key built-in libraries or namespaces imported across the codebase]

### 1.5 External Service Connections

| Connection | Type | Details | Risk |
|---|---|---|---|
| [Storage engine] | [Relational / Document / File / In-memory] | [Connection details, hardcoded path?] | [RISK level] |
| [Other service] | [File / Network / Inter-process] | [Description] | [RISK level] |

### 1.6 Recommended Target Layer Pattern

[Describe the recommended abstract architecture for the reimplemented system using standard pattern names only. Do not name any specific framework or product.]

| Layer | Responsibility | Maps from Source Codebase |
|---|---|---|
| Presentation Layer | [All user-facing interaction] | [Screen logic modules] |
| Application Layer | [Use case orchestration] | [Extracted from user action handlers] |
| Domain Layer | [Business rules and entities] | [Extracted from inline logic] |
| Infrastructure Layer | [Storage, I/O, external calls] | [Inline storage commands] |

### 1.7 Portability Flags

| # | Item | Risk | Notes |
|---|---|---|---|
| P-1 | [e.g. Hardcoded absolute file path to local storage] | [PORTABILITY: RISK] | [Description and recommended resolution] |
| P-2 | [e.g. Dependency on a platform-specific UI toolkit] | [PORTABILITY: RISK] | [Description] |

---

## LAYER 2 — Data Model Document

> See [Appendix A — Layer Descriptions](#appendix-a--layer-descriptions) for guidance on what this layer covers and why it matters.

### 2.1 Persistent Storage Overview

[Brief description of the persistence mechanism: type (relational, document, flat file, in-memory), location, how it is initialised, and number of entities or tables.]

### 2.2 Entity Catalogue

> Use one block per entity. Repeat the pattern below for every table or domain object.

---

**ENTITY: [EntityName]**
Description: [What this entity represents in the business domain.]

| Attribute | Canonical Type | Constraints | Notes |
|---|---|---|---|
| [attribute_name] | Integer | Required, Unique, Auto-generated | Surrogate key |
| [attribute_name] | Text | Required, Max [N] chars | [Note] |
| [attribute_name] | Decimal | Required, > 0 | [RISK: HIGH] if stored as floating-point |
| [attribute_name] | Boolean | Required | [Note] |
| [attribute_name] | DateTime | Optional | [RISK: MEDIUM] — confirm timezone handling |
| [foreign_key] | Integer | Required | Foreign reference to [OtherEntity] |

**Invariants:**
- INVARIANT-[n]: [Statement of a condition that must always be true for this entity]

**Migration notes:**
- [Any notes on data quality, precision risks, or structural changes recommended]

---

> Repeat ENTITY block for each table / domain object.

### 2.3 Relationship Catalogue

| Relationship | Cardinality | Description |
|---|---|---|
| [EntityA] → [EntityB] | 1 to N | [Plain English description of the relationship] |
| [EntityB] → [EntityC] | N to 1 | [Plain English description] |

### 2.4 Canonical Type Mapping Reference

> This table maps common source-language primitive types to canonical types used throughout this document. Extend the Source Type column to match the actual source language of the codebase being analysed.

| Source Language Type | Storage Representation | Canonical Type | Notes |
|---|---|---|---|
| Small integer (16-bit) | INTEGER | Integer | |
| Integer (32-bit) | INTEGER | Integer | |
| Long integer (64-bit) | INTEGER | Integer | Flag if values may exceed 32-bit range |
| Character string | TEXT | Text | Always capture max length if enforced |
| Boolean / bit flag | INTEGER (0 / 1) or BOOLEAN | Boolean | Confirm storage representation |
| Floating-point (32 or 64-bit) | REAL | Decimal | [RISK: HIGH] — precision loss for financial values |
| Fixed-precision decimal | NUMERIC or DECIMAL | Decimal | Prefer fixed-precision storage for financial values |
| Date and/or time | TEXT (ISO 8601) or TIMESTAMP | DateTime | [RISK: MEDIUM] — confirm timezone handling requirement |
| Binary / byte array | BLOB or BINARY | Blob | |
| Absent / null value | NULL | Null | Flag nullable fields used as control flags |
| Named constant set | INTEGER or TEXT | Enumeration | List all named values and their meanings explicitly |

### 2.5 Data Quality Risk Register

| # | Risk | Severity | Affected Entity / Attribute | Recommended Resolution |
|---|---|---|---|---|
| DQ-1 | [e.g. Price stored as floating-point] | [RISK: HIGH] | [EntityName.attribute] | [e.g. Store as integer minor units] |
| DQ-2 | [e.g. DateTime with no timezone context] | [RISK: MEDIUM] | [EntityName.attribute] | [e.g. Enforce UTC storage] |

---

## LAYER 3 — Business Logic Document

> See [Appendix A — Layer Descriptions](#appendix-a--layer-descriptions) for guidance on what this layer covers and why it matters.

### 3.1 Business Rule Catalogue

> Use one block per rule. Assign sequential RULE-n identifiers.

---

**RULE-[n]: [Short Rule Name]**
Category: [Validation / Calculation / Workflow / Access Control / Invariant]
Trigger: [What causes this rule to execute]
Source: [Source module name and method / handler name]

Description:
[Plain English statement of the rule. No source-language syntax.]

Pseudocode:
```
PROCEDURE [RuleName]([param]: [Type], ...) RETURNS [Type]
  PRECONDITION: [condition that must be true on entry]
  BEGIN
    IF [condition] THEN
      [action]
    ELSE IF [condition] THEN
      [action]
    ELSE
      RAISE ERROR([ERROR_CODE], '[message]')
    END IF
    RETURN [value]
  END
```

References: (→ L2.[EntityName]) (→ L5.[OperationName])

---

> Repeat RULE block for each business rule.

### 3.2 State Transition Tables

> Include one table per entity that has a defined lifecycle or status field.

**Entity: [EntityName] — Status Lifecycle**

| From State | Event / Trigger | To State | Guard Condition |
|---|---|---|---|
| [STATE_A] | [Event description] | [STATE_B] | [Condition that must be true] |
| [STATE_B] | [Event description] | [STATE_C] | [Condition] |

### 3.3 Business Invariants

| # | Invariant | Enforced By |
|---|---|---|
| INVARIANT-1 | [Statement — e.g. Stock quantity must never be negative] | [RULE-n] |
| INVARIANT-2 | [Statement] | [RULE-n] |

### 3.4 Domain Constants

| Constant | Value | Purpose |
|---|---|---|
| [CONSTANT_NAME] | [value] | [What this value controls] |

---

## LAYER 4 — Interaction Model Document

> See [Appendix A — Layer Descriptions](#appendix-a--layer-descriptions) for guidance on what this layer covers and why it matters.

### 4.1 Screen Inventory

| Screen ID | Source Module | Purpose | Entry Trigger |
|---|---|---|---|
| SCR-01 | `[ScreenModuleName]` | [One-line purpose] | [e.g. Application launch] |
| SCR-02 | `[ScreenModuleName]` | [One-line purpose] | [e.g. User initiates Add action] |

### 4.2 Screen Specifications

> Use one block per screen. Repeat for every screen in the inventory.

---

**SCREEN: SCR-[nn] — [Screen Name]**
Source Module: `[ScreenModuleName]`
Purpose: [One sentence]
Entry conditions: [What must be true before this screen is shown]
Exit conditions: [What state change occurs when the user leaves]

**Data displayed:**

| Field | Source Entity / Attribute | Mode |
|---|---|---|
| [Field label] | [Entity.attribute] | Read-only / Editable |

**User actions:**

---

ACTION: [Action Name]
Trigger: [What the user does — e.g. clicks Save button]
Precondition: [What must be valid before this action executes]
System response: [What the system does]
Failure path: [What is shown if precondition fails]
Pseudocode:
```
PROCEDURE [ActionName]([params])
  BEGIN
    [logic]
  END
```
References: (→ L3.RULE-[n]) (→ L5.[OperationName])

---

> Repeat ACTION block for each user action on this screen.

---

> Repeat SCREEN block for each screen in the inventory.

### 4.3 Navigation Graph

```
[SCR-01 Name] --[event]--> [SCR-02 Name]
[SCR-01 Name] --[failure]--> [SCR-01 Name, error shown]
[SCR-02 Name] --[event]--> [SCR-03 Name]
```

---

## LAYER 5 — Service Operations Catalogue

> See [Appendix A — Layer Descriptions](#appendix-a--layer-descriptions) for guidance on what this layer covers and why it matters.

### 5.1 Operations Summary

| Op ID | Name | Type | Invoked From |
|---|---|---|---|
| OP-01 | [OperationName] | QUERY / COMMAND | (→ L4.SCR-[nn]) |
| OP-02 | [OperationName] | QUERY / COMMAND | (→ L4.SCR-[nn]) |

### 5.2 Operation Records

> Use one block per operation. Repeat for every distinct data operation in the system.

---

**OPERATION: OP-[nn] — [Operation Name]**
Type: [COMMAND — changes state / QUERY — reads state only]
Description: [Plain English — what this operation does]
Invoked from: (→ L4.SCR-[nn], [Action name])

**Inputs:**

| Parameter | Canonical Type | Required | Validation |
|---|---|---|---|
| [param_name] | [Type] | Yes / No | [Rule or constraint] |

**Outputs:**

| Field | Canonical Type | Notes |
|---|---|---|
| [field_name] | [Type] | [e.g. Assigned by storage layer] |

**Preconditions:**
- [Condition that must be true before execution]
- [Condition]

**Postconditions:**
- [Guaranteed state change after successful execution]
- [Condition]

**Error states:**

| Code | Condition | Recovery |
|---|---|---|
| [ERROR_CODE] | [What triggers this error] | [What the caller should do] |

**Pseudocode:**
```
PROCEDURE [OperationName]([param]: [Type], ...) RETURNS [Type]
  PRECONDITION: [condition]
  BEGIN
    IF [guard condition] THEN
      RAISE ERROR([ERROR_CODE], '[message]')
    END IF
    [result] := [Repository].[method]([params])
    RETURN [result]
  END
```

References: (→ L2.[EntityName]) (→ L3.RULE-[n])

---

> Repeat OPERATION block for each operation.

---

## LAYER 6 — Security & Access Control Document

> See [Appendix A — Layer Descriptions](#appendix-a--layer-descriptions) for guidance on what this layer covers and why it matters.

### 6.1 Role Definitions

| Role | Description | Capabilities |
|---|---|---|
| [ROLE_NAME] | [Who holds this role] | [What they can do at a high level] |

### 6.2 Access Control Matrix

| Operation (→ L5) | [Role A] | [Role B] | [Role C] | Unauthenticated |
|---|---|---|---|---|
| [OP-01 Name] | ALLOW | DENY | DENY | DENY |
| [OP-02 Name] | ALLOW | ALLOW | DENY | DENY |

### 6.3 Authentication & Session Flow

**Authentication:**
```
PROCEDURE Authenticate(username: Text, credential: Text) RETURNS Session
  BEGIN
    record := IdentityStore.findByUsername(username)
    IF record is Null THEN
      RAISE ERROR(AUTH_FAILED, 'Unknown user')
    END IF
    IF NOT VerifyCredential(credential, record.storedCredential) THEN
      RAISE ERROR(AUTH_FAILED, 'Invalid credential')
    END IF
    RETURN Session.create(record.userId, record.role)
  END
```

**Session validation:**
```
PROCEDURE ValidateSession(token: Text) RETURNS Identity
  BEGIN
    session := SessionStore.find(token)
    IF session is Null OR session.isExpired THEN
      RAISE ERROR(SESSION_INVALID, 'Session not found or expired')
    END IF
    RETURN session.identity
  END
```

**Authorisation check:**
```
PROCEDURE Authorise(identity: Identity, operation: Text) RETURNS Void
  BEGIN
    IF NOT AccessPolicy.allows(identity.role, operation) THEN
      RAISE ERROR(ACCESS_DENIED, 'Insufficient permissions')
    END IF
  END
```

### 6.4 Security Risk Register

| # | Risk Name | Severity | Location | Finding | Remediation |
|---|---|---|---|---|---|
| SEC-1 | [e.g. Injection risk — unsanitised text field] | [RISK: CRITICAL] | `[ModuleName]` → `[Method]` | [Description of the vulnerability] | [Technology-agnostic corrective action] |
| SEC-2 | [e.g. Hardcoded storage path] | [RISK: HIGH] | `[ModuleName]` | [Description] | [Remediation] |
| SEC-3 | [e.g. Plaintext credential storage] | [RISK: CRITICAL] | `[ModuleName]` | [Description] | [Remediation] |

### 6.5 Sensitive Data Inventory

| Field | Entity | Sensitivity | Current Handling | Required Handling |
|---|---|---|---|---|
| [field_name] | [EntityName] | [PII / Financial / Credential] | [e.g. Plaintext] | [e.g. Hashed / Encrypted] |

---

## LAYER 7 — Test Specification Document

> See [Appendix A — Layer Descriptions](#appendix-a--layer-descriptions) for guidance on what this layer covers and why it matters.

### 7.1 Unit Test Catalogue

> Group test cases by service or domain area.

**[Service / Domain Area Name]**

| Test ID | Given | When | Then |
|---|---|---|---|
| UT-[XX]-01 | [Precondition — system state] | [Operation invoked] (→ OP-[nn]) | [Expected outcome] |
| UT-[XX]-02 | [Precondition] | [Operation invoked] | [Expected outcome] |

> Repeat test group for each service area.

### 7.2 E2E User Journey Specifications

| Journey ID | Name | Steps |
|---|---|---|
| J1 | [Journey Name] | 1. [Step] 2. [Step] 3. [Step] ... Verify: [expected end state] |
| J2 | [Journey Name] | 1. [Step] ... |

### 7.3 Integration Test Map

```
[System Name] — Operation Test Map
├── [Domain Area]
│   ├── OP-[nn] [OperationName] — success, VALIDATION_ERROR, [other error codes]
│   └── OP-[nn] [OperationName] — success, NOT_FOUND, [other error codes]
├── [Domain Area]
│   ├── OP-[nn] [OperationName] — success, ALREADY_EXISTS, VALIDATION_ERROR
│   └── OP-[nn] [OperationName] — success, AUTH_FAILED
└── [Domain Area]
    └── OP-[nn] [OperationName] — success, VALIDATION_ERROR
```

### 7.4 Edge Case Register

| # | Edge Case | Expected Behaviour |
|---|---|---|
| EC-1 | [Description of the edge case] | [What the system should do] |
| EC-2 | [e.g. Empty string passed to ID generator] | [e.g. Raise VALIDATION_ERROR before any storage operation] |
| EC-3 | [e.g. Concurrent modification of same record] | [e.g. Optimistic concurrency — surface conflict to user] |

---

## QUALITY GATES CHECKLIST

- [ ] No source-language-specific syntax appears in any business rule description
- [ ] All data types use canonical vocabulary (Integer, Text, Decimal, Boolean, DateTime, Blob, Null, Enumeration)
- [ ] L2 uses ENTITY: format with Attributes, Invariants, Relationships, and Migration Notes
- [ ] L3 uses RULE-n format with Category, Trigger, Source, and PROCEDURE...BEGIN...END pseudocode
- [ ] L4 uses SCREEN: SCR-nn format with Entry/Exit Conditions and ACTION: pseudocode blocks
- [ ] L5 uses OPERATION: OP-nn format with Input/Output tables, Pseudocode, and Error States
- [ ] L6 includes PROCEDURE...BEGIN...END pseudocode for authentication, session validation, and authorisation
- [ ] No target-technology references anywhere (no protocol methods, serialisation formats, named libraries, or framework names)
- [ ] All injection risks are flagged [RISK: CRITICAL] in L6.4
- [ ] All hardcoded credentials and storage paths are flagged in L6.4 and L1.7
- [ ] Every source screen module has a corresponding SCREEN: block with Screen ID (→ L4.1, L4.2)
- [ ] All cross-references use standard (→ Lx.Identifier) notation
- [ ] A developer with no knowledge of the source language can implement any module from this document alone

---

## DOCUMENT METADATA

| Field | Value |
|---|---|
| Template version | 2.0 — Language-Agnostic Edition |
| Produced by | [Author / Tool] |
| Reviewed by | [Reviewer name] |
| Sign-off date | YYYY-MM-DD |
| Risk register reviewed by | [Technical lead name] |
| Risk register sign-off date | YYYY-MM-DD |

---

## APPENDIX A — Layer Descriptions

This appendix explains the purpose and intent of each layer. These descriptions are reference material for architects and analysts — they do not form part of the deliverable output.

---

### Layer 1 — System Architecture Document

Layer 1 answers the question *"how is this system put together?"* before you read a single line of logic. It maps the high-level structure — what the projects are, where the entry point is, which code handles which concern, what external libraries are pulled in, and what platform-specific items will become obstacles if the system is ever moved. Every other layer builds on this foundation. If Layer 1 is incomplete, the rest of the document has no reliable home.

---

### Layer 2 — Data Model Document

Layer 2 answers the question *"what does the system remember, and how is it structured?"* It extracts every piece of data the system persists — whether in a relational store, flat files, or in-memory structures — and describes it in terms that any storage technology can consume. The output is an entity catalogue with canonical types, a relationship map, and a register of data quality risks. This layer is the contract that both the backend storage designer and the domain layer developer work from.

---

### Layer 3 — Business Logic Document

Layer 3 answers the question *"what rules govern what the system does?"* This is the highest-value layer in the entire document. It extracts every business rule — validation, calculation, workflow decision, invariant — from wherever it is buried in the source code and restates it in plain English and pseudocode. Rules discovered here are completely independent of any UI, storage technology, or programming language. A developer who has never seen the original system must be able to read Layer 3 and know exactly what the system is supposed to enforce.

---

### Layer 4 — Interaction Model Document

Layer 4 answers the question *"what does the user see and do, and what does the system do in response?"* It documents every screen in the system — what data each screen displays, what actions the user can take, what conditions must be met before an action executes, and how the system responds to both success and failure. The output is entirely independent of any specific UI framework; it describes behaviour, not implementation. A UI designer can use this layer to create wireframes, and a frontend developer can use it to know exactly what logic sits behind each user action.

---

### Layer 5 — Service Operations Catalogue

Layer 5 answers the question *"what does the system do with data — what goes in, what comes out, and what can go wrong?"* Every distinct operation the system performs on persistent data or an external service gets its own record. Each record defines the operation's type (COMMAND if it changes state, QUERY if it only reads), its inputs with types and validation rules, its outputs, its preconditions, its postconditions, and every possible error state. The pseudocode makes the logic executable in any language. This layer is the primary contract for the backend developer, and it connects directly to both the business rules in Layer 3 and the screens in Layer 4.

---

### Layer 6 — Security & Access Control Document

Layer 6 answers the question *"who can do what, how is identity established, and where are the vulnerabilities?"* It documents every role in the system, maps each role's permissions against every operation from Layer 5, describes the authentication and session management flow in pseudocode, and produces a security risk register listing every vulnerability found in the source code. This layer is critical for any migration because legacy systems frequently contain risks — unsanitised inputs, hardcoded credentials, plaintext sensitive data — that must be explicitly documented and remediated before reimplementation, not discovered after deployment.

---

### Layer 7 — Test Specification Document

Layer 7 answers the question *"how do we know the reimplemented system is correct?"* It derives test cases directly from the business rules in Layer 3 and the operation contracts in Layer 5 — without assuming any specific test tooling. Every test is written in Given / When / Then format so it can be implemented in any test framework. This layer also captures user journeys (multi-step end-to-end flows), an integration test map showing which error codes each operation must handle, and an edge case register for boundary conditions found in the source code. Completing this layer before implementation begins turns the design document into a verification contract.
