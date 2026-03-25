# REDD Evaluation — Dimension Mapping

Full evidence criteria, penalty rules, and auto-cap thresholds for all eight
evaluation dimensions used by the `redd-generator-eval` skill.

**Read this file in full before scoring any dimension.**

---

## Scoring Rules (Apply to All Dimensions)

1. **Whole integers only** — scores are 1–10, no half-points.
2. **Evidence-first** — every score requires at least two specific pieces of evidence (file names, section references, quoted claims, or missing items).
3. **Penalties are cumulative** — apply every applicable penalty; do not skip.
4. **Auto-caps are hard limits** — if a cap triggers, the dimension cannot exceed that value regardless of other evidence.
5. **Bias toward strictness** — when evidence is ambiguous, score lower.
6. **Critical dimensions** (D1, D2, D3) — if any scores below 5, the entire evaluation auto-fails and composite is capped at 4.0.

---

## D1 — Input Coverage (20%) — CRITICAL

**Question:** Did the REDD capture everything present in the repository?

### What to check

**INVENTORY completeness:**
- Every source file in the repo appears in a Project Source Modules table
- No directories skipped without justification (only `node_modules/`, `vendor/`, `dist/`, `build/`, `__pycache__/`, `.git/` are legitimate skips)
- Every config and resource file appears in the Configuration & Resource Files table
- Summary counts match the actual tables

**Layer 2 completeness:**
- Every ORM model, schema definition, or storage struct found in the repo has an ENTITY block
- Every database table found in migration files or `CREATE TABLE` statements has an ENTITY block
- No entity present in the code is absent from the REDD

**Layer 3 completeness:**
- Every validation function, guard clause, and business calculation in service/handler files has a RULE block
- Every status/state transition in the code has a State Transition table

**Layer 4 completeness:**
- Every file classified as Screen/Form/View/Page/Component in the inventory has a SCREEN block
- No UI file present in the repo is absent from Layer 4

**Layer 5 completeness:**
- Every repository/DAO/service method that reads or writes persistent state has an OPERATION record
- Every external API call or service interaction has an OPERATION record

**Layer 6 completeness:**
- Every role or permission constant found in the code appears in the Role Definitions table
- Every operation from Layer 5 appears in the Access Control Matrix

**Layer 7 completeness:**
- Every RULE from Layer 3 has at least one unit test case
- Every OPERATION error code from Layer 5 appears in the Integration Test Map

### How to calculate coverage

For each category, compute: `coverage = (items in REDD) / (items in ground truth) × 100%`

Report coverage ratios for: source modules, entities, screens, operations, rules.

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| Any entire layer empty (L2–L7) when repo has relevant content | Cap at 4 |
| INVENTORY missing or has zero rows | Cap at 3 |
| Coverage ratio below 50% for any category | Cap at 5 |
| Coverage ratio below 25% for any category | Cap at 3 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each entity in repo but missing from REDD | −0.5 per entity (max −3) |
| Each screen in repo but missing from REDD | −0.5 per screen (max −3) |
| Each operation in repo but missing from REDD | −0.5 per operation (max −3) |
| Summary counts in INVENTORY do not match actual tables | −1 |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | 100% coverage across all categories; zero items found in repo that are absent from the REDD |
| 9 | 95%+ coverage; at most 1 trivial item missing (e.g., a helper utility) |
| 8 | 90%+ coverage; 1–2 minor items missing (e.g., a config key, a utility file) |
| 7 | 85%+ coverage; minor gaps in 1–2 layers only |
| 6 | 75%+ coverage; gaps across 2–3 layers (e.g., 3–4 entities or a full screen missing) |
| 5 | 60%+ coverage; noticeable omissions across multiple layers |
| 4 | 50%+ coverage; significant gaps — entire layer sections sparse |
| 3 | 35%+ coverage; large portions of the codebase not represented |
| 2 | 20%+ coverage; majority of repo content absent |
| 1 | Below 20% coverage; REDD covers less than a fifth of the repository |

---

## D2 — Translation Accuracy (20%) — CRITICAL

**Question:** Are all facts, entities, and logic in the REDD correct?

### Minimum spot-check requirement

Spot-check **at least 10 claims** distributed across layers:
- At least 3 entity attribute/type checks (Layer 2 vs. source code)
- At least 3 business rule logic checks (Layer 3 pseudocode vs. source code)
- At least 2 operation signature checks (Layer 5 vs. source code)
- At least 2 screen/action checks (Layer 4 vs. source code)

For each check, record: `claim location → source location → correct/incorrect → details`.

Calculate: `error rate = (incorrect checks) / (total checks) × 100%`

### What to verify per check

**Entity attributes:** Open the source file. Verify:
- Every attribute listed in the REDD exists in the code
- No attributes present in the code are missing from the REDD
- Canonical types correctly map from the source type (see Section 2.4)
- Constraints (Required, Unique, Max length) match the code declarations

**Business rules:** Open the source file. Verify:
- The rule description matches the actual logic
- The pseudocode control flow matches the actual code flow
- Error codes match actual raised/returned errors
- Preconditions match actual guard clauses at the top of the function

**Operations:** Open the source file. Verify:
- Input parameter names and types match actual function signatures
- Output fields match actual return values
- Postconditions match what the function actually guarantees
- Error states cover all actual error paths in the code

**Screen actions:** Open the source file. Verify:
- Displayed fields match what the UI actually renders
- Action pseudocode matches the actual event handler logic

### Critical accuracy failures (each triggers a penalty)

- Entity attribute listed as `Required` but column has no `NOT NULL` constraint
- Canonical type listed as `Integer` but source uses floating-point for a financial value
- RULE pseudocode shows `IF a THEN b` but actual code does `IF NOT a THEN b` (inverted logic)
- Operation listed as `QUERY` but it actually mutates state
- Error code name invented — does not appear anywhere in the source code
- Entity or attribute fabricated — does not exist in the codebase at all

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| Any inverted logic found | Cap at 6 |
| Any fabricated entity or attribute (does not exist in code) | Cap at 5 |
| Error rate above 30% | Cap at 4 |
| Error rate above 50% | Cap at 2 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each inverted logic instance | −2 per instance |
| Each fabricated claim (entity/attribute/error code not in source) | −2 per instance |
| Each wrong type mapping | −1 per instance |
| Each wrong constraint (Required/Optional mismatch) | −0.5 per instance (max −3) |
| Each missing attribute on a checked entity | −0.5 per instance (max −3) |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | All 10+ spot-checks verified correct; 0% error rate |
| 9 | 10%> error rate; only trivial inaccuracies (e.g., slightly off description wording) |
| 8 | 10–15% error rate; minor inaccuracies only (wrong constraint, minor type issue) |
| 7 | 15–20% error rate; no critical failures (no inversions, no fabrications) |
| 6 | 20–25% error rate; or 1 critical failure found |
| 5 | 25–30% error rate; multiple non-critical inaccuracies |
| 4 | 30–40% error rate; material errors including wrong types or missing attributes |
| 3 | 40–50% error rate; inverted logic or fabricated claims found |
| 2 | 50%+ error rate; document cannot be trusted without full re-verification |
| 1 | Majority of claims contradict the source code |

---

## D3 — Template Adherence (15%) — CRITICAL

**Question:** Is every section of `REDD_Template.md` correctly and fully populated?

### What to check section by section

**Header fields:** System Name, Repository, Date of Assessment, Analyst, Report Version — all populated.

**INVENTORY:**
- Solution/Workspace Structure table has at least one row
- At least one Project Source Modules table present
- Configuration & Resource Files table populated
- Summary Counts table populated with actual numbers (not `N`)

**Layer 1:**
- 1.1 is 2–4 paragraphs (not a single sentence)
- 1.2 has a named Startup Object and at least 3 startup sequence steps
- 1.3 has the concern table filled with actual locations
- 1.4 has at least one row (or explicitly states no external dependencies)
- 1.5 has at least one row (or explicitly states no external connections)
- 1.6 has the layer pattern table filled
- 1.7 has at least one portability flag (or explicitly states none found)

**Layer 2:**
- 2.1 is at least one paragraph
- At least one `ENTITY:` block present with Attributes table, Invariants, Migration notes
- 2.3 Relationship Catalogue populated
- 2.4 Type Mapping table extended with source language types
- 2.5 Data Quality Risk Register populated

**Layer 3:**
- At least one `RULE-n:` block with Category, Trigger, Source, Pseudocode, References
- 3.2 State Transition Tables present for entities with status fields
- 3.3 Business Invariants table populated
- 3.4 Domain Constants table populated

**Layer 4:**
- 4.1 Screen Inventory table populated
- At least one `SCREEN: SCR-nn` block with all sub-sections
- 4.3 Navigation Graph present

**Layer 5:**
- 5.1 Operations Summary table populated
- At least one `OPERATION: OP-nn` block with all sub-sections including pseudocode

**Layer 6:**
- 6.1 Role Definitions table populated
- 6.2 Access Control Matrix covers all operations
- 6.3 All three pseudocode blocks present (Authenticate, ValidateSession, Authorise)
- 6.4 Security Risk Register populated
- 6.5 Sensitive Data Inventory populated

**Layer 7:**
- 7.1 Unit Test Catalogue with at least one test group
- 7.2 E2E Journey Specifications with at least one journey
- 7.3 Integration Test Map tree present
- 7.4 Edge Case Register populated

**Quality Gates Checklist:** All items ticked or explicitly addressed.

**Document Metadata:** All fields populated (Produced by, Template version — Reviewed by and Sign-off dates may be Pending).

### Placeholder check
Search the REDD for any remaining `[bracket]` text from the original template. Any found that are not `[Not found in codebase]` is a D3 failure.

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| Any entire layer missing (all sections empty) | Cap at 3 |
| More than 5 unfilled template placeholders remaining | Cap at 5 |
| Quality Gates Checklist absent or all items unticked | Cap at 4 |
| Block format consistently wrong (e.g., no PROCEDURE...BEGIN...END) | Cap at 5 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each missing required section heading | −1 per heading (max −4) |
| Each unfilled `[bracket]` placeholder (not `[Not found in codebase]`) | −0.5 per placeholder (max −3) |
| Each layer with no block-format entries when content exists in repo | −1 per layer |
| Document Metadata completely empty | −1 |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | Every section populated; zero unfilled placeholders; all block formats correct; Quality Gates complete |
| 9 | All sections present; 1 minor formatting issue; all content substantive |
| 8 | 1–2 minor sections thin or slightly malformed; no missing layers |
| 7 | All layers present; 2–3 sections incomplete but no structural gaps |
| 6 | Several sections incomplete; some placeholders remaining; most layers populated |
| 5 | Multiple incomplete sections; 1 layer notably sparse |
| 4 | Multiple layers sparse; block formats frequently incorrect |
| 3 | 2+ layers mostly empty; template structure partially broken |
| 2 | Majority of template sections skipped or empty |
| 1 | Template structure broken; document is not a valid REDD |

---

## D4 — Source Traceability (12%)

**Question:** Can every claim in the REDD be traced to a specific source location?

### What to check

**Layer 3 RULE blocks:** Does each block have a `Source:` field naming the module and method?

**Layer 4 SCREEN blocks:** Does each block have a `Source Module:` field naming the exact file?

**Layer 5 OPERATION blocks:** Does each block have an `Invoked from:` field with a `(→ L4.SCR-nn)` reference?

**Cross-layer references:** Are `(→ Lx.Identifier)` links used consistently?
- SCREEN ACTIONs reference `(→ L3.RULE-n)` and `(→ L5.OP-nn)`
- OPERATION blocks reference `(→ L2.EntityName)` and `(→ L3.RULE-n)`
- Layer 7 tests reference `(→ OP-nn)`

**Gap handling:** Where information was not found, is it explicitly marked `[Not found in codebase]` rather than silently omitted or silently invented?

### How to measure

Count total blocks that should have source attribution. Count blocks that actually have it. Calculate: `traceability ratio = attributed / total × 100%`

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| No `Source:` fields on any RULE block | Cap at 4 |
| No cross-layer `(→ Lx.Identifier)` references anywhere | Cap at 3 |
| Traceability ratio below 50% | Cap at 5 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each RULE block missing `Source:` field | −0.5 (max −3) |
| Each SCREEN block missing `Source Module:` | −0.5 (max −3) |
| Each OPERATION block missing `Invoked from:` | −0.5 (max −3) |
| Silent omission of a gap (no `[Not found in codebase]` marker) | −1 per instance (max −3) |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | 100% traceability; all blocks attributed; all cross-references present and correct |
| 9 | 95%+ traceability; 1 missing attribution |
| 8 | 90%+ traceability; occasional missing source attribution; cross-references mostly present |
| 7 | 80%+ traceability; source fields present but some cross-references missing |
| 6 | 70%+ traceability; some cross-references missing |
| 5 | 60%+ traceability; source fields present in most blocks but cross-references sparse |
| 4 | 50%+ traceability; source fields frequently missing |
| 3 | 35%+ traceability; most blocks lack source attribution |
| 2 | Below 35%; almost no source attribution; document cannot be verified |
| 1 | No traceability; all claims are unattributed |

---

## D5 — Synthesis Quality (12%)

**Question:** Are the seven layers internally coherent and correctly cross-connected?

### What to check

**L3 → L4 connections:** Do SCREEN ACTION pseudocode blocks reference the correct RULE-n identifiers? Are the rules cited actually relevant to the action described?

**L4 → L5 connections:** Do SCREEN ACTIONs invoke the correct OP-nn identifiers? Does the operation type (COMMAND/QUERY) match the action's intent?

**L5 → L2 connections:** Do OPERATION blocks reference the correct entity names from Layer 2? Are the input/output types consistent with the entity attribute types?

**L5 → L6 connections:** Does the Access Control Matrix in Layer 6 cover every operation defined in Layer 5? No operation should be absent from the matrix.

**L3 → L7 connections:** Does every RULE-n in Layer 3 have at least one corresponding unit test in Layer 7? Are the error codes tested in L7.3 the same error codes defined in L5?

**Conflict handling:** If the same entity or rule appears differently in two layers, is the conflict surfaced explicitly rather than silently resolved?

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| Layers contradict each other (e.g., entity required in L2, optional in L5) | Cap at 5 |
| Zero cross-layer references in entire document | Cap at 3 |
| Access Control Matrix missing operations that exist in Layer 5 | Cap at 6 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each unsurfaced contradiction between layers | −2 per instance |
| Each Layer 5 operation absent from Layer 6 Access Control Matrix | −0.5 (max −3) |
| Each Layer 3 rule with no corresponding Layer 7 test | −0.5 (max −3) |
| Each wrong cross-reference (points to non-existent identifier) | −1 per instance (max −3) |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | All cross-layer references correct; no conflicts; layers tell a consistent story |
| 9 | 1 minor cross-reference gap; no material conflicts |
| 8 | Minor cross-reference gaps; no material conflicts |
| 7 | Several missing cross-references; layers mostly coherent |
| 6 | Cross-references present but with gaps; 1 unsurfaced conflict |
| 5 | Cross-references sparse; some layers feel disconnected |
| 4 | Frequent missing or wrong cross-references; layers feel disconnected |
| 3 | Cross-layer references largely absent; multiple contradictions |
| 2 | Each layer reads as an isolated document |
| 1 | Layers contradict each other; document is internally inconsistent |

---

## D6 — Clarity & Readability (10%)

**Question:** Can the intended audience use this document without consulting the source code?

### What to check

**Pseudocode hygiene:** Search all `PROCEDURE...BEGIN...END` blocks for:
- Source-language keywords (`def`, `class`, `fn`, `func`, `var`, `let`, `const`, `:=`, `->`, `=>`, `self.`, `this.`)
- ORM method calls (`session.add()`, `db.save()`, `repository.save()`)
- Framework-specific syntax

Count total violations.

**Type vocabulary:** Search the document body (outside Section 2.4) for raw source-language types (`int`, `str`, `float`, `bool`, `string`, `number`, `double`, `datetime`). All should have been replaced with canonical types.

Count total violations.

**Technology references:** Search outside Section 1.4 for named frameworks, libraries, protocols, or serialisation format names. These should not appear in business logic descriptions, pseudocode, or layer descriptions.

**Plain English descriptions:** Are entity descriptions, rule descriptions, and operation descriptions written in plain English that a developer from any background can understand?

**Contradictions:** Are there any statements in the document that contradict each other (e.g., an entity described as optional in L2 but required in an L5 precondition)?

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| More than 10 source-language syntax violations in pseudocode | Cap at 4 |
| More than 5 raw source-language types outside Section 2.4 | Cap at 5 |
| Any contradiction found between sections | Cap at 6 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each source-language keyword in pseudocode | −0.5 per instance (max −4) |
| Each raw type outside Section 2.4 | −0.5 per instance (max −3) |
| Each framework/library name outside Section 1.4 | −0.5 per instance (max −2) |
| Each contradiction between sections | −1 per instance (max −3) |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | Zero source-language syntax; zero raw types; plain English throughout; no contradictions |
| 9 | 1 minor lapse (e.g., a single stray keyword); otherwise clean |
| 8 | 2–3 minor lapses (e.g., a stray `None` instead of `Null`); still fully readable |
| 7 | 4–5 lapses; document is readable but not fully language-agnostic |
| 6 | Several syntax lapses or raw types; still broadly readable with effort |
| 5 | Frequent source-language syntax mixed with canonical; document is partially language-locked |
| 4 | Source-language syntax dominates pseudocode; requires source knowledge |
| 3 | Pseudocode is barely distinguishable from source code |
| 2 | Pseudocode is effectively source code; document is language-locked |
| 1 | Document is incomprehensible without reading the original codebase |

---

## D7 — Insight & Value Add (7%)

**Question:** Does the REDD surface observations the reader would not easily find themselves?

### What to check

**Security risk register (L6.4):** Are the findings specific (naming the exact file and method) rather than generic ("input validation is missing")? Do they cover all the pattern types: injection, hardcoded credentials, plaintext storage, missing auth checks, no session expiry?

**Portability flags (L1.7):** Are flags specific and actionable? Do they go beyond obvious items (hardcoded paths) to include subtler risks (platform-specific APIs, locale assumptions)?

**Data quality risks (L2.5):** Are risks tied to specific entity/attribute combinations with specific recommended resolutions?

**Recommended architecture (L1.6):** Does it genuinely analyse the current layer separation and recommend improvements, or does it just restate the existing structure?

**Edge cases (L7.4):** Are edge cases derived from actual boundary conditions observed in the code (e.g., specific maximum lengths, specific concurrent access patterns), or are they generic boilerplate?

**Business invariants (L3.3):** Are invariants non-obvious conditions that a developer might miss, or just restatements of obvious constraints?

### How to classify findings

For each insight section, classify entries as:
- **Specific** — names a file, method, entity, or attribute; describes a concrete condition
- **Generic** — could apply to any codebase (e.g., "validate all inputs", "use prepared statements")

Calculate: `specificity ratio = specific entries / total entries × 100%`

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| All security risks are generic (no file/method names) | Cap at 4 |
| L1.6 recommended architecture is a copy of current structure | Cap at 5 |
| Specificity ratio below 30% | Cap at 4 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each generic security risk (no file/method cited) | −0.5 (max −3) |
| Each generic edge case (not derived from actual code boundary) | −0.5 (max −2) |
| L1.6 is a restatement of current structure with no analysis | −2 |
| L2.5 risks are generic with no entity/attribute specificity | −1 |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | Insightful findings throughout; 90%+ specificity; risks are non-obvious and actionable |
| 9 | 80%+ specificity; several non-obvious findings; 1–2 generic items |
| 8 | 70%+ specificity; several genuine insights; most risk registers are specific |
| 7 | 60%+ specificity; meaningful analysis in most insight sections |
| 6 | 50%+ specificity; some specific findings mixed with generic ones |
| 5 | 40%+ specificity; mostly surface-level observations |
| 4 | 30%+ specificity; mostly generic observations; few findings go beyond template prompts |
| 3 | Below 30% specificity; minimal analytical value |
| 2 | Mechanical extraction only; no added analytical value |
| 1 | Template sections filled with boilerplate; no insight whatsoever |

---

## D8 — Actionability (4%)

**Question:** Can a developer immediately build from this document without asking a single question?

### What to check

**Layer 2:** Could a developer create every database table/schema from the ENTITY blocks alone? Are all constraints, types, and relationships specified clearly enough?

**Layer 3:** Could a developer implement every business rule from the pseudocode alone, without needing to read the original source?

**Layer 5:** Could a developer implement every operation from the pseudocode and error state tables alone?

**Layer 7:** Could a QA engineer implement every test case from the Given/When/Then descriptions alone, using any test framework?

**Ambiguity check:** Is there any section where a developer would need to make an assumption or ask a clarifying question before proceeding? Count ambiguous sections.

### Auto-cap rules

| Condition | Cap |
|-----------|-----|
| Any Layer 5 operation pseudocode missing or empty | Cap at 5 |
| Layer 2 entities missing type information | Cap at 4 |
| More than 3 ambiguous sections identified | Cap at 5 |

### Penalty deductions

| Condition | Penalty |
|-----------|---------|
| Each operation with missing or incomplete pseudocode | −1 (max −3) |
| Each entity with missing type or constraint information | −0.5 (max −3) |
| Each test case too vague to implement | −0.5 (max −2) |
| Each section requiring clarification before implementation | −0.5 (max −3) |

### Scoring anchors

| Score | Evidence |
|-------|----------|
| 10 | Every section is self-contained; zero clarifications needed; a developer could build without any questions |
| 9 | 1 minor ambiguity that a developer could resolve with a reasonable assumption |
| 8 | 2 minor ambiguities; all pseudocode is implementable |
| 7 | 3–4 minor ambiguities; most sections are immediately actionable |
| 6 | Several sections require minor clarification; core sections (L2, L5) are actionable |
| 5 | Multiple sections need clarification; some pseudocode is incomplete |
| 4 | Multiple sections require significant clarification before implementation |
| 3 | Core sections (L2, L5) are not implementable without follow-up |
| 2 | Document cannot be implemented without substantial follow-up |
| 1 | Document is not usable as an implementation contract |
