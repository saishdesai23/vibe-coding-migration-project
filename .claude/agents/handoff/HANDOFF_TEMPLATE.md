# Agent Handoff Record

This file is written by an agent on completion and read by the orchestrator
to derive inputs for the next phase. Each field is required.

---

## Metadata

| Field | Value |
|---|---|
| Agent | {{AGENT_NAME}} |
| Phase | {{PHASE_NUMBER}} |
| Status | {{STATUS}} |
| Timestamp | {{TIMESTAMP}} |
| Duration | {{DURATION}} |

---

## Inputs Received

| Input | Path |
|---|---|
{{#inputs}}
| {{name}} | `{{path}}` |
{{/inputs}}

---

## Outputs Produced

| Output | Path | Verified |
|---|---|---|
{{#outputs}}
| {{name}} | `{{path}}` | {{verified}} |
{{/outputs}}

---

## Derived Values for Next Phase

These values are extracted by the orchestrator to construct the next agent's input.

| Key | Value |
|---|---|
{{#derived}}
| {{key}} | `{{value}}` |
{{/derived}}

---

## Eval Scores (if applicable)

| Eval Report | Score |
|---|---|
{{#scores}}
| {{report}} | {{score}} |
{{/scores}}

---

## Errors (if any)

{{#errors}}
- **{{step}}**: {{message}}
{{/errors}}
{{^errors}}
None.
{{/errors}}

---

## Notes

{{notes}}
