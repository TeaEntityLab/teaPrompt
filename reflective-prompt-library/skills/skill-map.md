# Reflective Skill Map

This file maps the prompt library into a small skill/workflow set.

## Core Architecture

Choose [strictness](reflective-dispatch/SKILL.md#strictness-ladder) before a workflow. The list below is a menu, not a pipeline. A prompt can be enough; a skill describes a procedure, not a grant of permission. [Try a task](../README.md#try-one-task) to see where a decision changes the next step.

The library contains many prompts, but the core routing layer intentionally stays
bounded at nine registered workflow skills (including the reflective-minimality gate). Nine is the current cardinality, not an optimality claim. Frozen means gated, not never: a tenth core workflow skill requires recurrence evidence and explicit human approval.

1. `reflective-dispatch`
2. `reflective-brief`
3. `reflective-spec-plan`
4. `reflective-implement`
5. `reflective-review`
6. `reflective-research`
7. `reflective-risk`
8. `reflective-handoff-retro`
9. `reflective-minimality`

This keeps invocation simple while preserving prompt depth as source material.

## Module Contract Standard

To ensure structural consistency across the repository, two contract forms are supported:

### 1. Active Core Contract (5-Field)
The active core implementation of the workflow skills utilizes a highly compact, operational contract to maximize context efficiency during runtime execution:

*   **Trigger**: Intent signals for activation, not exact magic words.
*   **Methods**: The named reasoning or execution procedures it utilizes.
*   **Output**: The minimum required artifact or response shape.
*   **Never**: Specific failure behaviors the skill must avoid.
*   **Escalation**: When to route to another skill or require Human Review.

*Example: [reflective-review module contract](reflective-review/SKILL.md#module-contract).*

### 2. Target Design Schema (9-Field Specification)
For complex domain packs, external workflows, or future evolutions of the core library, the recommended standard specification is expanded to support thorough governance:

*   **Trigger**: Cues and activation conditions.
*   **Goal**: Actionable definition of what the skill must accomplish.
*   **Inputs**: Required background data, files, or state.
*   **Procedure**: Step-by-step reasoning or tool checklists.
*   **Output**: The target response shape or deliverable format.
*   **Quality Gate**: Hard verification criteria to prevent false success.
*   **Failure Modes**: Pitfalls, cognitive fallacies, or bugs to avoid.
*   **Human Review**: Exact halting criteria for developer sign-off.
*   **Handoff**: State transfer formats for multi-agent workflows.

Routing fairness rule:
- Same intent should map to the same canonical route even when phrasing differs.
- Trigger cues are examples, not a required phrase list.

## Prompt-to-Skill Mapping

| Prompt Area | Workflow Skill |
| --- | --- |
| Core minimal, core short, master, daily minimal, global controller, agent selection, artifact promotion, workflow recipes | `reflective-dispatch`, `reflective-brief` |
| Socratic, critical thinking, counterargument, falsifiability, Why/What/How/Done, Task start | `reflective-brief`, `reflective-review` |
| Spec writer, usage-first, task slicer, test designer (plan-only), workflow design (plan-only), workflow engine, SOP compiler, workflow acquisition | `reflective-spec-plan`, with `04-agent/workflow-engine.md` and `04-agent/sop-compiler.md` as supporting source material |
| Implementation agent, executable tests, test design during code work, local feedback, Codex/OpenCode, `AGENTS.md`, `cursor-rules` | `reflective-implement` |
| Code reviewer, review-rating-fix | `reflective-review` |
| Minimality, anti-overengineering, YAGNI, stdlib/native/dependency ladder | `reflective-minimality`, with `reflective-review` or `reflective-implement` as needed |
| Context engineering, long context, Gemini long document, research, scaffold provenance, external adoption review | `reflective-research`, with `04-agent/agent-scaffold-provenance.md` as supporting source material |
| High-risk and runtime trust boundaries | `reflective-risk`, with `04-agent/runtime-trust-boundary.md` as supporting source material |
| Context handoff, retro, memory consolidation, `PROJECT_KNOWLEDGE.template.md` | `reflective-handoff-retro` |

## Installation Notes

Install the whole skill directory, not just `SKILL.md`: some packages require `TEMPLATES.md` or `ARTIFACTS.md` alongside it. The [installation guide](../SKILL_INSTALLATION.md) covers host paths, optional examples and commit-pinned copies.

## Registered domain packs (not core routing)

These optional packs produce scripts, contracts, verification maps, evaluation records or lint reports. They are not selected by `reflective-dispatch` route rows; the host invokes them directly. The [registry](../plans/validate_skill_examples.py) (`DOMAIN_PACK_SKILLS`) lists the current set. The original [flow-control decision](../plans/flow-control-pack-panel-record-2026-07-11.md) covers the two flow packs.

| Pack skill | Use when | Route elsewhere when |
| --- | --- | --- |
| `flow-control-generator` | User wants a **runnable one-pass** flow script (pipeline, fan-out/fan-in, conditional routing, DAGs, orchestrator-workers) over a host CLI | No-code workflow spec → `reflective-spec-plan` with `04-agent/workflow-engine.md`; iterative loops → `flow-loop-harness` |
| `flow-loop-harness` | User wants a **runnable loop** script (loop until verified, ralph-style backlog, writer–critic rounds) with external verifiers and caps | Recurring objective check → primary workflow + in-repo `verifier/test` artifact (Acquisition L3); durable multi-session workflow → `reflective-spec-plan` |
| `agent-governance-scaffold` | User wants **governance scaffolding** for an effect-producing agent (four-power split, capability tokens, broker receipts, lease-keyed effect budgets, L0–L5 acceptance ladder, constitutional paths, named approval, mutation/canary set) | Flow/loop control scripts → `flow-control-generator` / `flow-loop-harness`; governance workflow/spec on paper (no emitted contract files) → `reflective-spec-plan`; high-risk auth/permission review → `reflective-risk` |
| `governed-delivery` | User wants a task **delivered end-to-end under governance** (gate sequence, oracle manifest, task packet, failure-signature exits, decorrelated verification, evidence ledger, named acceptance record, autonomy envelope) as an emitted delivery contract set | Effect authority, capability tokens, broker receipts → `agent-governance-scaffold`; iteration → `flow-loop-harness`; fixed topology → `flow-control-generator`; no-code delivery spec → `reflective-spec-plan`; side effects → `reflective-risk` first |
| `verification-map-generator` | User wants a product repo given an **agent-drivable verification surface** (VERIFY.md control doc, features/ map routing feature areas to drive commands, optional locked acceptance spec) so a fresh agent can verify and classify failures | One-off manual check → run the check directly; no-code test plan → `reflective-spec-plan`; loop-until-verified scripts → `flow-loop-harness` |
| `headless-agent-cli-contract` | User wants to invoke a **named third-party agent CLI headlessly** — per-provider recipe (prompt transport, headless permission flags, output isolation, side-channel strip list, zero-cost inventory probe first, `BLOCKED` when no non-interactive mode) | Multi-step orchestration around the call → `flow-control-generator`; whether to call a model at all → `reflective-minimality`; billing or permission-widening → `reflective-risk` |
| `arm-blinded-eval-harness` | User wants a **with/without-skill pilot where the scorer must not see arm labels** — label-stripped candidate extraction, sealed arm map, pre-score leak assertion, discarded-invocation ledger | One-off comparison → run both arms manually; proven-composite claims at n=1 → `reflective-research` evidence-tiering |
| `acceptance-join-validator` | User wants to **lint a repo's REQ/AC acceptance surface** — every ID resolves to a locked runnable check, duplicates/dangling/orphans flagged, static resolvability (never executes) | Repo has no REQ/AC surface → vacuous pass, don't run; executing the checks → host test runner |
| `golden-benchmark-runner` | User wants a **baseline-vs-skill comparison over the golden task corpus** — paired arms, deterministic structural scoring, declared LLM-judge slot, confound-carrying ledger | Single-arm measurement → run the task directly; semantic-quality claims → `reflective-review` on outputs |
| `router-trace-linter` | User wants to **check a router's route trace against the Router Output Contract** — field presence, parseable confidence, downgrade/deferral rationale (R5/R7), high-risk Human Review (R4) | Judging whether a deferral was *justified* → `reflective-review`; no trace artifact → run the router first |

Trigger fairness: words like "orchestration plan", "resumable workflow", "pipeline", "deliver", "autonomous", or "unattended" without explicit script/runner/loop or governed-end-to-end intent still follow the nine core routes per `plans/ROUTING_CONTRACT.md`.
