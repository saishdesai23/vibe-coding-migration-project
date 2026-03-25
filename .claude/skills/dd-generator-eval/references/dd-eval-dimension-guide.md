# DD Eval — Dimension Guide

Defines exactly what to check, how to gather evidence, penalty rules, and
auto-cap thresholds for each of the eight evaluation dimensions.

Read this file **in full** before scoring any dimension.

---

## Global Rules

| Rule | Requirement |
|---|---|
| **Evidence first** | Score only after collecting specific evidence. Never estimate. |
| **Cite exactly** | Every rationale must name a specific DD section, REDD layer, TDD item ID, ASD section, or repo file. |
| **Cross-check inputs** | D1 and D2 require opening the source inputs (REDD, TDD, ASD, repo), not just reading the DD. |
| **Whole integers only** | All scores are 1–10 whole integers. No half-points. |
| **No inflation** | 10 means zero issues found. "Good enough" earns 7–8. |
| **Bias toward strictness** | When evidence is ambiguous, score lower not higher. |
| **Penalties are cumulative** | Apply every applicable penalty. Do not selectively skip. |
| **Auto-caps are hard limits** | If a cap triggers, the dimension cannot exceed the cap regardless of other evidence. |

---

## D1 — Input Coverage (20%) — CRITICAL

**Question:** Did the DD extract all relevant content from all five inputs?

### What to check

**From the REDD:**
1. **L2 Entities** — Count in REDD-L2, count in DD Section 3.1. List missing by name.
2. **L3 Business Rules** — Count RULE-x in REDD-L3, count in DD Section 4.3. List missing IDs.
3. **L4 Screens** — Count SCR-xx in REDD-L4, count in DD Sections 4.1/4.2/5.1. List missing IDs.
4. **L5 Operations** — Count OP-xx in REDD-L5, count in DD Sections 6.1/6.2. List missing IDs.
5. **L6 Roles** — Count in REDD-L6, count in DD Section 7.2. List missing names.
6. **L7 Test paths** — Check REDD-L7 critical journeys appear in DD Section 8.3.

**From the TDD:**
7. **Critical items** — List all. Check DD Sections 1.3/7.4 for explicit mitigations.
8. **High items** — List all. Check DD Sections 1.3/7.4.

**From the ASD:**
9. **Tech stack** — Count rows in ASD vs DD Section 1.2.
10. **Folder structure** — Check ASD conventions reflected in DD Section 2.3.
11. **Testing thresholds** — Check ASD thresholds appear in DD Section 8.5.

**From the source repo:**
12. **Feature modules** — List top-level modules. Check DD Section 2.2.

**From DD_Template.md:**
13. **Template sections** — Count `##`/`###` headings in template vs DD.

### Penalty rules

| Condition | Penalty |
|---|---|
| Any REDD L2 entity missing from DD Section 3.1 | -1 per entity |
| Any Critical TDD item without explicit mitigation | -2 per item |
| Any High TDD item without mitigation | -1 per item |
| Entire REDD layer (all items in L3/L4/L5) absent | Auto-cap at 3 |
| ASD tech stack missing 3+ categories | -2 |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | Zero gaps across all five inputs. Every item accounted for. |
| 8–9 | 1–2 minor omissions (a Medium TDD item, a minor ASD config). No Critical/High gaps. |
| 7 | Up to 2 missing screens, 3 missing rules, or 1 missing High TDD item. |
| 5–6 | A REDD layer partially covered, or 2+ High TDD items unmitigated. |
| 3–4 | An entire REDD layer absent, or all Critical TDD items unmitigated. |
| 1–2 | Most inputs ignored. DD represents a fraction of what inputs contain. |

---

## D2 — Translation Accuracy (20%) — CRITICAL

**Question:** Are facts, entities, relationships, and logic correctly represented?

### What to check

1. **Entity field accuracy** — Pick 3 REDD-L2 entities. Compare every field to DD Section 3.1. Check for renamed fields, wrong types, added fields.
2. **Business rule fidelity** — Pick 5 RULE-x from REDD-L3. Check DD Section 4.3 captures intent without distortion.
3. **Operation mapping** — Pick 3 OP-xx from REDD-L5. Check DD Section 6.2 for correct HTTP method, endpoint, DTO types.
4. **TDD mitigation accuracy** — For each Critical/High item in DD Sections 1.3/7.4, check the mitigation actually addresses the named issue (not generic text).
5. **ASD technology choices** — Check DD Section 1.2 against ASD. Flag any library not in the ASD.
6. **Role-permission accuracy** — Compare DD Section 7.2 against REDD-L6.
7. **Route accuracy** — Compare DD Section 5.1 against REDD-L4 screen list.
8. **Folder structure** — Compare DD Section 2.3 against ASD conventions.

### Penalty rules

| Condition | Penalty |
|---|---|
| Fabricated entity/rule/operation (not in any input) | -1 per fabrication |
| 3+ fabrications found | Auto-cap at 4 |
| Inverted business rule logic | -2 per rule |
| Library in DD not sanctioned by ASD | -1 per library |
| Role-permission matrix with wrong assignments | -1 per 2 wrong cells |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | Zero factual errors across all checked items. |
| 8–9 | 1–2 minor inaccuracies (version string, one field name). No logic errors. |
| 7 | A few inaccuracies — wrong DTO type, one misattributed mitigation, one unsanctioned library. |
| 5–6 | Noticeable inaccuracies — role matrix errors, 2+ unsanctioned libraries. |
| 3–4 | Significant errors — inverted logic, fields consistently wrong, ASD choices ignored. |
| 1–2 | DD contradicts inputs in material ways. |

---

## D3 — Template Adherence (15%) — CRITICAL

**Question:** Is every template section fully populated with no placeholders remaining?

### What to check

**Step 1 — Build template checklist from DD_Template.md:**
1. Every `##` and `###` heading (the complete section list).
2. Every `[placeholder]` string and its location.
3. Every "Repeat per..." instruction and expected repetition count.
4. Every code block with `[target-language]` tag.
5. Mermaid diagrams in Sections 2.1 and 5.3.
6. Appendix A checkbox count.

**Step 2 — Diff DD against checklist:**
1. Search DD for any remaining `[placeholder]` strings.
2. Verify every template section exists and is non-empty.
3. Verify "Repeat per..." expansions have correct count.
4. Verify code blocks use actual language string, not `[target-language]`.
5. Verify Mermaid diagrams are syntactically valid.
6. Verify Appendix A checkboxes are `[x]` or have explicit notes.

### Penalty rules

| Condition | Penalty |
|---|---|
| Each unresolved `[placeholder]` string | -1 per placeholder |
| 5+ unresolved placeholders | Auto-cap at 4 |
| Entire template section missing | -2 per section |
| 3+ template sections missing | Auto-cap at 3 |
| "Repeat per..." under-expanded by 50%+ | -2 per block |
| Code blocks still using `[target-language]` | -1 per block |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | Zero placeholders. All sections present and non-empty. All repeats correct. Code blocks tagged. Mermaid valid. Appendix complete. |
| 8–9 | 1–3 minor gaps (one terse section, one Appendix item unchecked, one repeat off by 1). |
| 7 | 4–6 gaps or one sub-section missing. |
| 5–6 | Multiple sections missing or placeholder text. One full section largely unfilled. |
| 3–4 | Large portions unfilled. Several placeholders remain. Structural deviations. |
| 1–2 | Template largely unused or structurally different from DD_Template.md. |

---

## D4 — Source Traceability (10%)

**Question:** Can every claim be traced to a specific input?

### What to check

1. **Tag density** — Scan Sections 1.2, 4.3, 6.2, 7.4. Count rows with `[Source: ...]` tags vs total rows.
2. **Critical decisions** — Every tech choice (1.2), TDD mitigation (7.4), and business rule (4.3) must have a source tag.
3. **Silent inferences** — Identify claims not traceable to any input and not flagged as inferences.
4. **Conflict disclosure** — If repo contradicts REDD, check for `[Source: repo — <file>]` note.

### Penalty rules

| Condition | Penalty |
|---|---|
| Tech choice in Section 1.2 without source tag | -1 per 3 untagged |
| TDD mitigation in Section 7.4 without source tag | -1 per untagged |
| Silent inference on high-stakes decision | -2 per inference |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | All critical decisions tagged. No silent inferences. Conflicts disclosed. |
| 8–9 | >90% of critical decisions tagged. 1–2 minor silent inferences. |
| 7 | ~75% tagged. A few tech choices or rules lack tags. |
| 5–6 | ~50% tagged. Several high-stakes decisions untraceable. |
| 3–4 | Tags sparse and inconsistent. Most decisions untraceable. |
| 1–2 | No source tagging evident. |

---

## D5 — Synthesis Quality (12%)

**Question:** Were all four inputs intelligently reconciled?

### What to check

1. **ASD <> REDD** — Section 1.5 maps source to ASD target constructs. Section 2.2 module names follow ASD conventions while mapping REDD-L1 subsystems.
2. **TDD <> DD** — Section 1.3 mitigations use ASD-sanctioned solutions, not generic text. Section 7.4 cites both TDD source and ASD strategy.
3. **REDD <> ASD in data model** — Section 3.1 entity types use REDD fields mapped to ASD syntax. Section 3.5 schemas enforce REDD-L3 rules via ASD validation library.
4. **Repo <> REDD** — DD notes discrepancies between repo and REDD.
5. **Cross-layer connections** — Section 4.3 references 3.5, Section 7.5 references 4.3, Section 8.1 references 4 and 6.
6. **Migration Philosophy** — Section 1.4 reflects synthesis of REDD (what exists), TDD (what's broken), ASD (what's mandated).

### Penalty rules

| Condition | Penalty |
|---|---|
| TDD mitigation is generic text ("use best practices") not ASD-specific | -1 per generic mitigation |
| No cross-layer connections between any DD sections | Auto-cap at 5 |
| Migration Philosophy is a flat list with no rationale | -2 |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | All four inputs seamlessly reconciled. Cross-layer connections explicit. Conflicts surfaced. |
| 8–9 | Strong synthesis with 1–2 missed connections. |
| 7 | Mostly synthesised but one input treated superficially. |
| 5–6 | Two inputs well integrated; others contribute minor touches. Cross-layer sparse. |
| 3–4 | Inputs treated in isolation. No visible reconciliation. |
| 1–2 | DD reads as if drawn from one input only. |

---

## D6 — Clarity & Readability (8%)

**Question:** Can a developer unfamiliar with the source system understand and act on the DD?

### What to check

1. **Executive Summary** — Gives enough context without reading REDD or TDD.
2. **Construct Glossary (1.5)** — Concrete examples, not just one-to-one mappings.
3. **Code blocks** — Idiomatic, readable target-language code with meaningful names.
4. **Business rules (4.3)** — Implementable without guessing intent.
5. **Component spec (4.2)** — "Responsibilities" cells specific enough to implement from.
6. **Test scenarios (8.1/8.2)** — Given/When/Then rows precise enough to write tests from.
7. **Consistency** — Names used consistently across all sections.

### Penalty rules

| Condition | Penalty |
|---|---|
| Code blocks use source language instead of target language | -2 |
| Naming inconsistencies across sections (e.g. different entity names for the same thing) | -1 per inconsistency |
| 3+ sections require consulting REDD to understand | -2 |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | Publication-ready. A developer implements from the DD alone. |
| 8–9 | Very readable with 1–2 minor clarity gaps. |
| 7 | Mostly clear but 3–5 sections require consulting REDD. |
| 5–6 | Readable in parts; several sections terse or use undefined abbreviations. |
| 3–4 | Multiple sections require significant interpretation. |
| 1–2 | Inaccessible without full knowledge of source inputs. |

---

## D7 — Actionability (10%)

**Question:** Can a code-generation agent produce working code from the DD alone?

### What to check

1. **Code generation readiness** — Pick 3 sections (e.g. 3.1, 6.2, 8.4). Could a code agent produce working code without reading REDD/TDD/ASD?
2. **Implementation skeletons** — Are patterns in 6.3, 7.1, 7.3 specific enough to implement from?
3. **Test spec completeness** — Do 8.1/8.2 scenarios specify which endpoint to mock, which component to render?
4. **Environment setup** — Does 2.4 list all env variable names for local dev?
5. **CI config** — Does 8.5 provide exact commands and thresholds?
6. **Open questions** — Count points where a developer must make a design decision not in the DD.

### Penalty rules

| Condition | Penalty |
|---|---|
| Each open question requiring a design decision | -1 per question (max -4) |
| Section 3.1 entity types not copy-pasteable (pseudocode, not real syntax) | -2 |
| No CI config in Section 8.5 | -1 |
| Test scenarios lack specificity (no mock targets, no component names) | -2 |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | Zero open questions. Code agent can produce working code from every section. |
| 8–9 | 1–2 minor open questions that don't block implementation. |
| 7 | 3–5 open questions. Most sections actionable but some need minor choices. |
| 5–6 | Several sections require design decisions not in the DD. Skeletons too abstract. |
| 3–4 | Many open questions. Developer needs REDD and ASD alongside the DD. |
| 1–2 | DD is not independently actionable. |

---

## D8 — Insight & Value Add (5%)

**Question:** Did the DD surface non-obvious patterns or architectural reasoning?

### What to check

1. **Migration Philosophy (1.4)** — Explains *why* each Replicate/Redesign/Drop/New decision, not just lists them.
2. **Risk mitigations (1.3)** — Specific and prescriptive (names exact library/pattern), not generic.
3. **Non-obvious connections** — Explicit connections across REDD layers the REDD itself didn't make.
4. **TDD as design driver** — TDD findings actively shape design (not just listed as mitigations).
5. **Construct glossary depth (1.5)** — Explains architectural implications, not just maps names.
6. **Test rationale (8)** — Explains *why* E2E vs integration vs unit for specific flows.

### Penalty rules

| Condition | Penalty |
|---|---|
| Migration Philosophy is a flat list with no "why" | -2 |
| All TDD mitigations are generic one-liners | -2 |
| Section 1.5 is a simple rename table with no context | -1 |

### Scoring guide

| Score | Criteria |
|---|---|
| 10 | Multiple genuine insights. Non-obvious connections drawn. TDD shapes design. Real reasoning in 1.4. |
| 8–9 | Several clear insights. Well-reasoned Migration Philosophy. At least one non-obvious connection. |
| 7 | Some insightful moments but mostly mechanical. Section 1.4 rationale present but thin. |
| 5–6 | Occasional insight. Predominantly straight extraction. TDD mitigations generic. |
| 3–4 | Largely mechanical. No reasoning beyond "copy from input". |
| 1–2 | Purely mechanical copy-across. No added value. |

---

## Scoring Checklist

Complete before writing any rationale:

- [ ] D1: Counted entities, rules, screens, ops, roles from REDD. Listed Critical/High TDD items. Checked ASD tech rows. Surveyed repo modules. Compared all to DD.
- [ ] D2: Cross-checked 3 entities, 5 rules, 3 operations, all TDD Critical mitigations, all ASD tech choices. Ran fabrication detection.
- [ ] D3: Read DD_Template.md. Built section list, placeholder list, repeat list, Appendix A count. Diffed DD against all four lists.
- [ ] D4: Sampled `[Source: ...]` tags in Sections 1.2, 4.3, 6.2, 7.4. Identified untraceable claims.
- [ ] D5: Checked all six synthesis points (ASD<>REDD, TDD<>DD, data model, repo<>REDD, cross-layer, Migration Philosophy).
- [ ] D6: Read Sections 1, 3.1, 4.2, 4.3, 5.3, 8.1 as a developer unfamiliar with the source.
- [ ] D7: Attempted to act on Sections 3.1, 6.2, 8.4 as a code generation agent. Noted open questions.
- [ ] D8: Identified non-obvious insights, cross-layer connections, TDD-driven design decisions.
