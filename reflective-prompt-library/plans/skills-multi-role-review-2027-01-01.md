# Multi-Role Evidence-Based Socratic Skills Review (2027-01-01)

Language: English

> **Status:** review and corrections applied. Five read-only parallel reviewer roles audited all 19 registered skills (9 frozen core + 10 domain packs), companion `TEMPLATES.md` / `ARTIFACTS.md`, all 19 `.examples.md` files, cheatsheets, navigation maps, and the Nov 2026–Jan 2027 survey corpus.

## Scope & Authorization

The initial review (2027-01-01) authorized direct edits but not a commit. After the five follow-up corrections, the owner separately authorized committing and pushing the reviewed changes, then updating existing Skill installations.

Standing Non-Goals preserved:
- Nine frozen core skills and ten registered domain packs unchanged in cardinality (no 10th core skill, no new pack).
- No TeaPrompt runtime, swarm, dependency, or router keyword tuning (`route_paraphrase_eval.py`, `ROUTE-004`, `ROUTE-005` untouched).
- No deletion of any WGS-X4b unit (`U01`–`U12`); formal dispositions remain `inconclusive`.
- No weakening of existing test oracles or verbatim adoption guards; single-seat placement (no duplicated closing checklists, per [ai-adoption-framework-review-2026-12-26.md](ai-adoption-framework-review-2026-12-26.md)).

## Evidence vs Inference

- **Verified (repo reads, grep, validators, and tests):**
  - Baseline before edits: `pytest` 1,845 passed; `lint_skills.py` 0 errors / 0 warnings; all 7 standalone validators passed.
  - Five parallel read-only reviewer roles (all single-model family — **one epistemic channel**, not independent multi-model verification):
    1. Core Skills Contract & Epistemic Auditor
    2. Domain Packs & Companion Artifacts Auditor
    3. Cross-Surface Consistency, Examples, Navigation & Cheatsheet Auditor
    4. Minimality, Anti-Bloat & Progressive Disclosure Red-Team Critic
    5. Research-to-Skills Evidence & Governance Gatekeeper (Nov 2026–Jan 2027 corpus)
  - Template bug reproductions verified directly in source: `router-trace-linter/TEMPLATES.md` case-sensitive `.endswith("non-")`; `governed-delivery/TEMPLATES.md` accepting float `0.0` as `exit_code: 0`.
  - [WGS-X4b](wgs-x4b-noop-hunt-plan-2026-11-26.md) completed one diagnostic cohort in two stages (125 + 19 outputs). Separately, [RFT-1](reliability-follow-through-2026-11-27.md) scored ten blinded repair snapshots in five complete pairs. Both arms passed 0/5 on the primary endpoint: preregistered `floor`, not an efficacy or equivalence finding. The continuation denied workspace writes; RFT-1 allowed fixture edits.
- **Inferred:**
  - Single-seat, narrow contract clarifications close self-contained installed-Skill gaps without causing attention crowding or breaking existing guards; behavioral improvement on live models remains `unverified` until measured in a controlled trial.
- **Unknown:**
  - Real-world host invocation counts for the domain packs ahead of the 2027-01-11 review; whether any edit changes live LLM pass rates across providers.

## Multi-Role Socratic Adjudication

### Adopted In-Place Repairs

**Core Skills (9):**
- `reflective-dispatch`: qualified `Strictness L3's` (GLOSSARY rule); added 3 body-cited `04-agent/` lenses to `Prompt Sources`.
- `reflective-brief`: deleted orphaned pre-portability line `"Use these library prompts for exact wording when needed:"` contradicting self-containment notice.
- `reflective-spec-plan`: moved the plan-level `Oracle manifest` out of the per-test block. Pair a denial at the actual caller with a legitimate allowed control. Only approval gates need same-revision hold/release and a substitution or wrong-destination negative ([Noodle](noodle-survey-2026-12-31.md)). Example 4 submits the substitute in a fresh run and checks requests as well as ref history. Example 5 uses synthetic tickets and stops at draft handoff.
- `reflective-implement`: defined `done` alongside `verified`, added `stale` to Sufficiency Gate, and expanded Verification exit-0 check to cover stop caps, dropped files, and layout-only restores ([agent-work-and-evidence-survey-2026-12-28.md](agent-work-and-evidence-survey-2026-12-28.md)).
- `reflective-review`: clarified non-editing and `reflective-risk` boundaries. Missing baseline evidence leaves origin unknown without changing current acceptance. The worked review distinguishes a failing probe from an unverifiable compatibility claim.
- `reflective-research`: added `optional State Ledger` to Module Contract Output; added prompt-injection user-disclosure duty to Workflow step 5 (matching `04-agent/runtime-trust-boundary.md` and `reflective-implement`); updated State Ledger column to `Source / Attester` matching `High-Volatility Facts`; added `04-agent/external-adoption-review.md` to `Prompt Sources`.
- `reflective-risk`: clarified outgoing-push earlier commits in data-egress manifest trigger ([agentflow-8.4.1-delta-survey-2026-09-30.md](agentflow-8.4.1-delta-survey-2026-09-30.md) 10.0.4 delta); appended effect-level multi-route confinement + attempted-and-blocked / allowed-control pairing after verbatim `Sink inventory:` pin ([nvidia-noca-survey-2026-12-23.md](nvidia-noca-survey-2026-12-23.md)); added `04-agent/external-adoption-review.md` to `Prompt Sources`.
- `reflective-handoff-retro`: added `Claims Ledger` and cross-phase status-family naming rule ([GLOSSARY.md](../GLOSSARY.md#ledger-status-families)); appended open-request matching rule (session status, fetch receipt, or save/commit receipt ≠ answered request/decision).
- `reflective-minimality`: added Safety Floor bullet separating one-violation sensitivity from coverage and prohibiting routine-task averages from retiring rarely triggered safety controls ([agent-trust-pyramid-survey-2026-11-15.md](agent-trust-pyramid-survey-2026-11-15.md)); added `04-agent/artifact-promotion.md` and `04-agent/external-adoption-review.md` to `Prompt Sources`.

**Domain Packs, Templates & Regression Tests:**
- `flow-control-generator`: added `DAG executor` to description and Topology Selection table; scoped bash exit-5 vs Python `RuntimeError` remapping.
- `flow-loop-harness`: added reciprocal `flow-control-generator` exclusion in description; clarified exit-5 single-worker scope vs Multi-Wave; expanded `### Deterministic companion check (raise the ACCEPT floor)`; aligned Verification #3 `preflight()` timing with templates; inlined 3 Acquisition L3 gate names.
- `agent-governance-scaffold`: added reciprocal `governed-delivery` boundary. For these three packs, missing use evidence stays `unknown`. The [P6 merge review](checkpoint-2026-10-11-outcome.md#p6-outcome) does not replace the [flow](agent-flow-control-research-2026-07-11.md#demotion-triggers) or [governance scaffold](agent-governance-scaffold-adoption-2026-07-17.md#demotion-triggers) retirement conditions. The [six-pack decision](skills-survey-corpus-rethink-2026-11-26.md) did not extend its unrecorded-review trigger to these three.
- `governed-delivery`: added allowed-control probe pairing to `Host Preconditions` and `(2027-01-11)` to `Demotion Triggers`; fixed `TEMPLATES.md` float `0.0` `exit_code` check (`type(...) is not int`) + added `test_float_zero_exit_code_is_not_int_zero`.
- `verification-map-generator`: added `acceptance-join-validator` boundary in description; added `locked: true` note to optional `acceptance.yaml` step.
- `headless-agent-cli-contract`: clarified historical `evidence/task005/` label; added local-vs-server-side tool & nested-sandbox launch notes; added requested/answering model to receipt output; updated stale `Honest Limits` sandbox sentence without overclaiming egress-denied sandboxing.
- `arm-blinded-eval-harness`: kept the **zero observed blinded runs** retirement condition, not a requirement for conclusive efficacy. Dated evidence belongs in `Honest Limits`; generated notes describe only by-construction checks and what remains to verify. Inputs separate requested and answering models and guaranteed and hard resource limits. The description distinguishes `golden-benchmark-runner`.
- `acceptance-join-validator`: noted static-only in description; listed unquoted redirections and `unsupported shell form` for exit 2; qualified TeaPrompt self-run to checkout; stripped redundant prefix in `Prompt Sources`.
- `golden-benchmark-runner`: added `arm-blinded-eval-harness` boundary in description; qualified `plans/benchmark_tasks.py` for standalone installs; split requested vs answering model, added guaranteed/hard CPU-memory limits and `cost per accepted task` ([josh-strange-model-access-survey-2026-12-28.md](josh-strange-model-access-survey-2026-12-28.md)); added `Never` bullets for fallback attribution and per-case regression masking ([llm-likert-ssr-survey-2026-11-29.md](llm-likert-ssr-survey-2026-11-29.md)); added `Honest Limits` note on forced-injection selection limits; stripped redundant prefix in `Prompt Sources`.
- `router-trace-linter`: noted contract-completeness-only in description; expanded the dispatch-example check to three examples; fixed `TEMPLATES.md` case-sensitive `.endswith("non-")` bug + added `test_capitalized_non_prefix_does_not_trigger_r4`; stripped redundant prefix in `Prompt Sources`. Test coverage is not a CI receipt for the working tree.

**Navigation, Cheatsheets & Examples:**
- Added R13 quick-cue bullet and `DAG` cue to both `SKILL_TRIGGER_CHEATSHEET.md` and `.zh-TW.md`; unified `reflective-implement` zh-TW cue header under `何時用：`; restored `by-construction` disclosure on zh-TW `arm-blinded-eval-harness`.
- Updated `skills/skill-map.md` to cover omitted `04-agent/` and `06-repo/` prompt areas and `DAGs`.
- Updated eight example files: `reflective-research`, `reflective-review`, `arm-blinded-eval-harness`, `reflective-dispatch`, `reflective-spec-plan`, `reflective-risk`, `reflective-minimality` and `golden-benchmark-runner`. The risk example contrasts a runbook with an explicit request: neither makes a timed-out charge safe to repeat. The benchmark consumer reconciles the service and confirmed-model columns with the JSONL receipts, including fallback, unidentified and censored answers.

### Deliberately Rejected or Deferred

- **WGS-X4b deletions (`U01`–`U12`)**: rejected — all 12 formal dispositions remain `inconclusive`.
- **Closing-checklist repetition in `reflective-spec-plan`**: rejected — prior local test showed `swe-2-flash` approvals dropped 18/20 → 15/20.
- **`governed-delivery/ARTIFACTS.md` `evidence-ledger` `spec_version` schema change (DP-01)**: deferred to the 2027-01-11 review because adding a required field changes `validate_governance.py` and existing consumer tests; keep schema stable in this pass.
- **`agent-governance-scaffold` / `router-trace-linter` / `reflective-spec-plan` progressive-disclosure file splits**: deferred — all 19 `SKILL.md` files remain below the 20,000-character and 500-line lint limits; split only when headroom tightens or a selection/reading comparison justifies it.
- **Category E Adoption Guard Closure (converting legacy paragraph pins to structural assertions)**: deferred as a dedicated test-suite pass, separate from contract edits.
- **SCR-P6 (`reflective-research` tally duty move)** and **moving other `Never:`-seated duties**: held (3/3 vs 3/3 tie).
- **10th core skill, new domain packs, runtime/runner promotion, router tuning**: out of scope.
- **Pack `2027-01-11` usage-log backfill**: flagged for the upcoming 2027-01-11 checkpoint without altering the sealed 2026-10-11 log.

## Candidate Adoption Ledger

| ID | Candidate | Disposition | Review / reopen trigger |
| --- | --- | --- | --- |
| MRR-2027-01 | Narrow in-place edits across 9 core skills, 10 domain packs, 3 `TEMPLATES.md` files, cheatsheets, `skill-map.md`, 8 example files, 2 template regression tests and the golden ledger consumer | Applied (2027-01-01) | Revisit at 2027-01-11 pack review or if a live run shows attention crowding / regression |
| MRR-DP01 | Add `spec_version` to `governed-delivery/ARTIFACTS.md` `evidence-ledger` + `validate_governance.py` | Deferred | 2027-01-11 pack review or first GDR-6 consumer defect |
| MRR-GC01 | Adoption Guard Closure refactor for legacy Category E prose pins | Deferred | Next major prose tightening or structural-split pass |
| MRR-PD01 | Companion-file offload for `agent-governance-scaffold` / `router-trace-linter` / `reflective-spec-plan` | Deferred | Next edit pushing any `SKILL.md` over 19,500 chars or 20,000-char lint warning |

## Falsifiability

- This pass failed its structural integrity bar if `make all` exits nonzero, any `SKILL.md` exceeds 20,000 characters or 500 lines, any ROUTE-004/005 phrase leaks, or any existing test oracle is weakened.
- A substantive claim inside any edit is falsified if a live host execution shows worse task acceptance, dropped safety/authorization compliance, or a new false positive on an allowed-control / non-production case.
- Because the five reviewer roles shared one model family and no live LLM pilot was run, structural CI green proves contract consistency and template-rig checks only — not behavioral efficacy on models.
