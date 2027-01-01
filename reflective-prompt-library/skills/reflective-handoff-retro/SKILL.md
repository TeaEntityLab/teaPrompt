---
name: reflective-handoff-retro
description: Use this when a task needs context handoff, session transfer, context compaction, retrospective, reusable memory, process learning, or conversion of repeated experience into rules, checklists, skills, scripts, or tests.
license: MIT
metadata:
  risk_level: low
  human_review_required: false
  external_io: false
  context_load: medium
---

# Reflective Handoff Retro

**Type:** Prompt-level workflow

## Purpose

Preserve only the context needed for continuation and turn repeated lessons into maintainable process improvements.

## Module Contract

Trigger:
- Use when work needs session transfer, agent handoff, context compaction, retrospective, reusable memory, or conversion of repeated patterns into rules, skills, scripts, or tests.

Methods:
- Context distillation
- Decision capture
- Remaining-work inventory
- Authority boundary preservation
- Retrospective root-cause analysis
- Anti-regression rule extraction

Output:
- For handoff, output the handoff template with current state, decisions, artifacts, trust boundaries, risks, blockers, tests, and next action.
- For retro, output the retro template with process failures, reusable rules, and improvement candidates.
- Name an as-of date (`YYYY-MM-DD`) on every handoff and every retained memory, so a later reader can treat the packet as a dated lead.
- When durable project knowledge may have formed and the repository has a project-knowledge layer (or the user asks to establish one), append the Project-Knowledge Promotion Candidates contract below.

Never:
- Do not dump raw context when a compact continuation brief is enough.
- Do not turn one-off accidents into permanent bureaucracy.
- Do not omit blockers, skipped checks, or Human Review requirements.
- Do not treat the transcript as the source of record; assemble continuation state from canonical artifacts (spec, ledger, relevant files); a reset or compaction must not lose state.

Escalation:
- Route active implementation back to `reflective-implement`.
- Route unresolved high-risk blockers to `reflective-risk`.

## Handoff Workflow

Use when switching tools, agents, models, sessions, or context windows.

When the session kept a State Ledger (`reflective-implement`), a research ledger (`reflective-research`), a Claims Ledger (`reflective-review`), or a loop ledger (`flow-loop-harness` state files), attach it under `Files / Artifacts` — or summarize it only after the Continuation Packet check below confirms every identifier, count, command, and open unknown survived, including named invalidations and their affected decisions or steps — instead of re-deriving state from the transcript. When summarizing statuses across phases, name the source ledger's status family (brief, research, implement, or review) so equivalent epistemic states are not misread.

If an external mutation's outcome is still unknown, the handoff must preserve
the operation ID, exact parameter/resource/version binding, dispatch and receipt
evidence, sink idempotency/query contract, owner/deadline/budget, and the next
allowed reconciliation, compensation, or Human Review action. Put blind retry
under `Do Not Do`; never summarize `OUTCOME_UNKNOWN` as ordinary failure or
success.

```markdown
## As-of Date
## Goal
## Current State
## Decisions Made
## Assumptions
## Files / Artifacts
## Completed Work
## Remaining Work
## Risks
## Trust Boundaries / External Data
## Blockers
## Friction Notes — one line each: tried / expected / actual / suggested fix (or "None")
## Acceptance Criteria
## Commands / Tests Run
## Next Recommended Action
## Do Not Do
## Human Review Required
```

### Continuation Packet

A continuation packet carries the spec version, the State Ledger, oracle manifest status, open failure signatures, and named unknowns. It also lists the relevant files and the commands and tests run, so a continuation can rebuild the task packet (`reflective-implement`, `governed-delivery`). Use it as the handoff payload. Before handing it off, check the packet against its source artifacts for every identifier, count, command, and open unknown it must carry; a compaction that drops one has lost state, whatever its length.

It also carries named invalidations — claims or supports refuted, retracted, or superseded since recording, with the decisions or steps depending on them — and includes those invalidations and dependency links in the source-fidelity check.

When a task is waiting for a decision, distinguish work already authorized from the step that must wait. Carry the task and revision, who can decide, why their answer matters, and your recommendation. Give the successor the owner's actual reply from the task record and the next action it covers. Don't ask again if that answer still applies; a suggestion, a refusal, or an answer for a different scope does not authorize the blocked step. Match each open request to its actual reply and named deliverable before marking it closed — neither a host session status (`completed`/`aborted`), a source-fetch receipt, nor a verified save or commit receipt proves that every requested deliverable or open question was answered.

## Retro Workflow

Use after task completion:

```markdown
## What Went Well
## What Went Wrong
## Misunderstandings
## Wrong Assumptions
## Token or Time Waste
## Weak Gates
## Test Adequacy
## Overengineering / Underspecification
## Reusable Rules
## Skill / Script / Test Candidates
## Next Process Improvement
```

### Gate Retro

Gate retro: record which gates fired, which were bypassed, and which caught nothing; feed the result into policy change, and keep policy change separate from policy activation. Fill it from the run's gate evidence.

## Memory Consolidation

Only institutionalize repeated patterns:

- Repeated pattern
- Root cause
- New rule or checklist
- New skill or script candidate
- Anti-regression test
- Trust-boundary lesson, if external data, tools, or side effects contributed to the issue

- Quality gate: preserve a memory only when it is future-useful, durable beyond the current task, and self-contained for a reader without the original session. Exclude live task state and facts a routine source lookup can recover.
- Revalidation: treat recalled memory as a dated lead; re-check changeable facts against the current authoritative source before acting.
- Scope: distinguish a user's new default from an exception for one task. Only the former changes what a later task in the same scope should do. Check the next task's output, not whether a note was saved.
- As-of date: every retained item records when it was written (`YYYY-MM-DD`). That date ages the lead; it does not prove the fact is still true.

## Project-Knowledge Promotion Contract

Use this only when the repository has a project-knowledge layer or the user asks
to establish one. A retro may *propose* long-term knowledge; it does not silently
promote it.

```markdown
## Project-Knowledge Promotion Candidates

### Candidate: <short name>
- Claim / Procedure:
- Evidence of recurrence: <at least two independent occurrences, or one explicit project decision>
- Destination: governing principle | current direction | durable lesson | decision index | prompt lens | project-local skill | skill + verifier/test | runtime/orchestration | no change
- Authority class: project-design judgement | agent operating rule
- Proposed action: add | amend | supersede | retire | keep in draft
- Human approval: required | already granted | pending
- Source artifacts: <plans, tests, commits, incidents, or decisions>
- Review / retirement trigger:
```

Promotion rules:

- `project-design judgement` belongs in the project-knowledge artifact. It may
  guide product and architecture decisions but cannot authorize agent actions.
- `agent operating rule` belongs in `AGENTS.md` or the relevant `SKILL.md`, not
  in project knowledge.
- A repeated operation becomes a `project-local skill` candidate only when its
  recurrence, inputs, outputs, failure signals, and verification are concrete.
  Promotion requires human confirmation because executable knowledge has a
  larger failure surface than prose.
- The nine core workflow skills are frozen — frozen means gated, not never: a new core skill needs three-recurrence evidence (TeaPrompt tenth-core gate, distinct from the two-occurrence project-knowledge candidate field above) and explicit human approval; otherwise fold the material into an existing skill, lens, verifier/test, or no-change record.
- Prefer `skill + verifier/test` when the task recurs and objective deterministic pass/fail exists; use runtime/orchestration only for persistence, replay, cancellation, idempotency, role isolation, enforced transitions, side-effect gating, audit trail, or memory/identity ACLs that prompt/skill/verifier cannot guarantee.
- A one-off event remains in its plan, retro, or draft. Do not manufacture a
  permanent lesson merely to fill the knowledge file.
- Superseded decisions remain traceable through the decision index; record the
  transition instead of deleting the old rationale.

## Examples

Companion examples live in the installed `<skills-root>/examples/reflective-handoff-retro.examples.md` tree when examples are co-installed. They show expected handoff/retro shapes, not a separate runtime contract.

## Prompt Sources

*Provenance: TeaPrompt source-repository paths (`reflective-prompt-library/`), not runtime dependencies — the installed skill is self-contained.*

- `03-context/context-handoff.md`
- `04-agent/retro.md`
- `01-thinking/socratic-reviewer.md`
- `04-agent/memory-consolidation.md`
- `04-agent/artifact-promotion.md`
- `04-agent/runtime-trust-boundary.md`
- `06-repo/PROJECT_KNOWLEDGE.template.md`
