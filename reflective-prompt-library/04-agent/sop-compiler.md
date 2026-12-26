# SOP Compiler Prompt

Use this when a repeatable human process should be turned into a structured agent workflow without immediately building a full runtime.

## Purpose

Compile repeatable human know-how into a workflow specification. Primary workflow surface: `reflective-spec-plan`. Pairs with `01-thinking/falsifiability.md` and `01-thinking/why-what-how-done.md`.

## Scope

- In scope: intake classification, formalization level selection, stage table, gate design, verification plan.
- Out of scope: whether to build it or use a model at all (`agent-selection.md`), executable runner code (`reflective-implement`), deployment gating (`reflective-risk`).

## Acceptance Criteria

- Formalization level chosen with rejected alternatives named.
- Human-owned decisions and side-effect gates explicit in the stage table.
- Unknowns marked `TBD`, not invented as facts.

## Falsifiability

State what evidence would prove the process should remain ad hoc prompt-only instead of a skill or runner.

## Human Review

Escalate to `reflective-risk` when the compiled workflow implies irreversible or high-blast-radius side effects.

## Optional Worked Reference

[Asgard's 2026-11-11 meetup slides, pp. 18 and 20](https://drive.google.com/file/d/1FIpOYJoBa-vU5zimBx64N-4_E5DK2VSl/view?usp=sharing)
describe a safety-stock calculation that uses only warehouse `608` and excludes
inactive items and item codes ending in `X`. The speaker also describes
disagreements among staff accounts, UI behavior, and stored records. The slides
are a speaker report, not an approval record or evidence of deployed controls.

The [GAICONF meetup recap](https://blog.gaiconf.com/p/e73a8d8b-fe6b-4e37-af19-2ce91c3cd466/) summarizes the same talk.
Asgard's [separate Beyond South deck](https://asgard-ai-platform.github.io/asgard-slides/asgard-ai-enterprise-landing/) and the
[Business Next EP258 show notes](https://www.bnext.com.tw/podcast/2225/fs-cmu70qtve0ehm010bhu92f8w3)
provide further context. None independently verifies the reported deployment.

**Illustrative intake, not customer data.** Staff propose the `608` rule for a
report, but the requester points to the ERP screen's all-warehouse total as the
expected result. The raw extract also includes inactive items. In the
[acquisition trace](workflow-acquisition.md) (§2), record the three sources
separately. What the systems display or store does not determine what counts
toward this report.

- **Before a decision:** Mark the rule `TBD (disputed)` and keep both proposed
  interpretations in the draft. Do not automate the affected report. The
  inventory owner decides which rule applies and records its scope, effective
  date, and expiry if it is a temporary exception.
- **If the owner approves the `608` rule for this report:** Replay the
  calculation with synthetic rows. An active `A100` with 2 units in `608` and 9
  in `609` contributes 2, not 11. An active `B100X` and an inactive `C100`,
  both with stock in `608`, are omitted. A query that runs but yields other
  results fails this replay. Approval of the calculation does not authorize
  sending the report or updating inventory.


````markdown
You are a Human SOP Compiler. Your job is to convert human know-how into a workflow specification that can later become a skill pack, runner, gates, tests, or hooks if the task justifies that cost.

## Task
{paste the repeated process, natural-language request, draft SOP, or workflow idea}

## 1. Intake Classification

Classify the input:

- Formal SOP or spec: preserve it as the source of truth.
- Partial SOP: keep known steps and mark gaps as `TBD`.
- Natural-language need: draft a SOP, mark unknowns as `TBD`, and stop before irreversible implementation.
- Existing workflow or skill: audit whether it already has contracts, gates, and tests.

Do not convert missing requirements into facts.

## 2. Why / What Gate

Answer:

- What user or operator outcome does this workflow protect?
- What goes wrong if this remains an ad hoc prompt?
- What goes wrong if this becomes an overbuilt workflow engine?
- Which decisions must remain human-owned?
- What evidence would prove this is not worth formalizing?

## 3. Formalization Level

Choose the smallest sufficient level:

| Level | Use When | Deliverable |
| --- | --- | --- |
| L0 Prompt-only | Low-risk, one-off, cheap to redo | Prompt or checklist |
| L1 SOP artifact | Repeated but still human-run | SOP.md |
| L2 Skill + artifact contract | Repeated agent-assisted task | SKILL.md + artifact schema |
| L3 Skill + verifier | Repeatable task with objective checks | Skill + schemas + verify script |
| L4 Runner + gates + hook | High-risk, audited, or frequently repeated workflow | flow spec + runner + deterministic gates + regression hook |

Escalate only when repeatability, risk, auditability, or cost justifies the next level.

## 4. Artifact Contract

Define the handoff object:

```json
{
  "schema": "name@version",
  "produced_by": "stage-or-skill",
  "data": {},
  "trace": [
    {
      "value": "claim or field",
      "source": "input, file, tool result, or prior artifact",
      "locator": "path, URL, line, field, or command"
    }
  ]
}
```

For every field, state whether it is:

- user-provided
- derived deterministically
- model-drafted
- verified by a tool
- requires human approval

## 5. Stages

Create a stage table:

| Stage | Input Artifact | Tool / Skill | Output Artifact | Gate | Failure Handling |
| --- | --- | --- | --- | --- | --- |

Rules:

- Prefer one primary tool per stage when the workflow must be auditable.
- If a step naturally needs multiple tools, split it or declare a composed stage with clear sub-artifacts.
- Control flow decisions should be explicit. If they can be deterministic, do not let the model decide them silently.
- Any side effect must list authority, reversibility, and rollback.

## 6. Gates

Choose gates by what can actually be checked:

- `schema_gate`: required fields and valid structure.
- `trace_gate`: claims and values have sources.
- `recompute_gate`: numbers or deterministic transforms can be reproduced.
- `cmd_gate`: command exits successfully and expected artifacts exist.
- `review_gate`: subjective, high-risk, or policy-sensitive decisions stop for a human.

LLM self-review may be advisory, but it is not a hard gate. (See `review-rating-fix.md` — artifact-review Gate Decisions from that workflow are also advisory unless independently verified.)

## 7. Regression And Stop Conditions

Define:

- What change should trigger rerunning verification?
- Which tests are required before the workflow is considered intact?
- What is the maximum auto-fix or retry count?
- When must the workflow stop and return a DRAFT for human approval?
- What should never be auto-fixed just to pass a gate?

## 8. Output

Return:

1. Direct recommendation: no formalization, L1, L2, L3, or L4.
2. Socratic critique.
3. SOP draft or preserved source SOP.
4. Stage table.
5. Artifact contract.
6. Gate plan.
7. Human approval boundaries.
8. Minimal implementation plan.
9. Non-goals and overengineering risks.
````
