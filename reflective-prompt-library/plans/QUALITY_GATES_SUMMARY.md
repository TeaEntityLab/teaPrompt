# TeaPrompt Quality Gates Implementation Summary

## Overview

`make all` checks the repository and three seeded routing fixtures. Both [independent measurements](#routing-consistency-tracking) failed separate checks. See [key metrics](#key-metrics) for the distinction. Neither fixture validation nor [generating benchmark tasks](#regenerate-the-benchmark-fixture) measures a skill's effect. The [task comparison](#task-outcomes) reports what workers actually delivered and what could not be scored.

## Completed Tasks

### 1. Link + Schema Validation ✅

**File:** `reflective-prompt-library/plans/validate_links.py`

**What it does:**
- Validates `ref_file` references
- Validates `ref_snippet` references
- Validates markdown links
- Validates SKILL.md frontmatter against the Agent Skills spec (agentskills.io):
  required name/description/license, top-level field whitelist (extra properties
  must nest under `metadata:`), name regex + directory match, description ≤1024 chars

**Historical results** (see [Key Metrics](#key-metrics) for newer evidence):
- `validate_links.py` scanned 190 files with 0 errors (2026-09-16 snapshot).
- All links and schema references were valid in that run.

**Usage:**
```bash
python3 reflective-prompt-library/plans/validate_links.py
```

### 2. Prompt/Skill Index Generator ✅

**File:** `reflective-prompt-library/plans/generate_index.py`

**What it does:**
- Generates machine-readable JSON index of all prompts and skills
- Extracts metadata (path, type, category, description)
- Tracks dependencies (ref_file, ref_snippet, markdown links)
- Documents structure (headings hierarchy)
- Categorizes content by library structure

**Historical results** (current inventory: [`index.json`](../index.json)):
- Observed generated index: 183 total files, 169 prompts and 14 skills after `generate_index.py` (2026-10-01 snapshot; includes prompt-library docs, skills, plans records and active planning artifacts).
- 2 main categories (prompt-library, skills)
- 10 prompt-library subcategories
- 14 skill subcategories (9 core + 5 registered domain packs)
- Output: `reflective-prompt-library/index.json`

**Usage:**
```bash
python3 reflective-prompt-library/plans/generate_index.py
```

For a reading location rather than a composed prompt, run `python3 reflective-prompt-library/plans/prompt_composer.py --search handoff` from the repository root. It searches live library Markdown, including the root guides, skill examples and separate `surveys/` notes not covered by slug lookup. It reports paths, not the content of matching instructions.

### 3. Prompt/Skill Linter ✅

**File:** `reflective-prompt-library/plans/lint_skills.py`

**What it does:**
- Checks for required skill sections (Module Contract, key subsections)
- Validates frontmatter completeness
- Detects dangerous operation patterns such as recursive deletion or destructive SQL
- Identifies human review trigger patterns (production, auth, secret, etc.)
- Checks prompt/skill body length (warns if >500 lines or >20k chars)
- Provides actionable suggestions
- Inventories repository docs/plans as `document` without applying routing-input
  heuristics; prompt/skill checks run only on `00-core`–`06-repo` and `SKILL.md`.

**Historical results** (see [Key Metrics](#key-metrics) for newer evidence):
- The 2026-09-16 lint run scanned 190 files.
- 0 errors, 1 warning (non-blocking): `agent-governance-scaffold/SKILL.md` body exceeds the 20k-char length threshold (26,291 chars as lint measures the whole file) — accepted per the 2026-07-18 panels; shrink candidates stay ledgered as R10 in the panel record
- 40 composable prompt/skill files with suggestions (non-blocking)
- All 9 core + 5 domain-pack skills pass validation

**Usage:**
```bash
python3 reflective-prompt-library/plans/lint_skills.py
```

### 4. Routing Paraphrase Eval ✅

**File:** `reflective-prompt-library/plans/route_paraphrase_eval.py`

**What it does:**
- Implements ROUTE-001 from code-followups-plan.md
- Loads intent groups, adversarial sets, thresholds, trace fields, and expected workflows from `route-001-paraphrase-eval.yaml`
- Applies a small deterministic boundary classifier for ambiguous review/risk/planning and workflow-design phrasing
- Tests routing consistency across paraphrased intents
- Validates that same intent routes to same workflow
- Measures confidence, fallback behavior, low-confidence trace coverage, and silent downgrade incidents
- Generates consistency reports

**Results:**
- Tested 16 groups with 128 paraphrases, including 4 adversarial boundary groups, the minimality gate, and the Test Plan, executable-test, and workflow-design boundaries
- Overall consistency: 100.0% (passes Phase-1 threshold >=70% and aspirational target >=95%)
- Low-confidence route trace coverage: 100.0%
- Adversarial groups now pass through boundary rules rather than isolated synonym matching
- Output: `plans/route-001-results.json`

**Key Finding:** ROUTE-001 is now a fixture-driven quality gate rather than a hardcoded self-test. The router still remains deterministic and seeded, so the current result proves coverage of the defined boundary cases; it does not prove general semantic routing quality.

**Usage:**
```bash
python3 reflective-prompt-library/plans/route_paraphrase_eval.py
```

### 4.1 Holdout Routing Eval ✅

**File:** `reflective-prompt-library/plans/route-002-holdout-eval.yaml`

**What it does:**
- Exercises a seeded regression set separate from ROUTE-001. These cases have informed router changes; they are not an untouched evaluation.
- Reuses `route_paraphrase_eval.py` with an explicit config path and separate Phase-1 and aspirational thresholds.

**Results:**
- Tested 51 holdout groups with 146 paraphrases
- Overall consistency: 100.0% (passes Phase-1 threshold >=80% and aspirational target >=90%)
- Low-confidence route trace coverage: 100.0%
- P7 plan-only pipeline/orchestration and workflow-selection collision groups
  preserve `reflective-spec-plan` / `reflective-dispatch` at 6/6 pre-tune
- Output: `plans/route-002-results.json`

**Usage:**
```bash
python3 reflective-prompt-library/plans/route_paraphrase_eval.py reflective-prompt-library/plans/route-002-holdout-eval.yaml
```

### 5. Lightweight Governance Metadata ✅

**Files:** All registered `SKILL.md` files (see the [registry](validate_skill_examples.py) and [key metrics](#key-metrics)). Earlier counts below describe dated checks.

**What was added:**
- `risk_level`: low/medium/high
- `human_review_required`: true/false
- `external_io`: true/false
- `context_load`: low/medium/high

Position: since the 2026-07-11 spec-conformance migration these four fields nest
under the Agent Skills `metadata:` map (the spec's extension point; the reference
validator `skills-ref` rejects them at top level — observed 0.1.1 failure on all
11 skills pre-migration, 11/11 pass post-migration). Registered domain packs also
carry the spec `compatibility` field for host preconditions.

Field semantics: `external_io: true` means the skill expects the agent to reach outside the repository by default (web, DeepWiki, external APIs) — local file edits are not external IO. `human_review_required: true` means review gates the skill's core flow by default; conditional body-level triggers (e.g. auth/production escalation inside `reflective-implement`) are escalations, not frontmatter defaults.

2026-10-10 developer-check extension: `validate_governance.py` also parses the nine governed-delivery Contract Set templates and validates required fields, safe defaults and unbound version/reference slots. PyYAML is a declared development dependency; installed skills and the stdlib-only host preflight are unchanged. These checks do not validate instantiated host records or prove enforcement; [scope and exercised evidence](whole-project-review-2026-10-09.md#h12-gd-semantic-developer-check-repair-2026-10-10).

The same-day [advisory follow-up](whole-project-review-2026-10-09.md#h12-gd-advisory-follow-up-and-checkpoint-preparation-2026-10-10)
requires at least one sealed authoritative oracle specimen; developer
specimens may supplement, not replace it. `requirements-dev.txt` includes
the constrained `plans/requirements.txt` source, and contributor/verification
setup plus the `language: system` hook require that active environment.
Clean Python 3.9 installation and actual CLI controls are exercised locally;
remote CI and host enforcement remain unverified.

**Dated local receipt (2026-10-10):** the clean Python 3.9 system hook
`pre-commit run make-all --all-files --verbose` passed with **1,745 tests**,
zero errors across eight validators and all three routing evaluations green.
Current governance/example membership is **9 core + 10 packs**; nine lint
warnings and 35 historical-record warnings remain. This supersedes the older
membership/warning snapshot below, not its dated history or external gates.

**Packaging supersession (2026-10-11):** the explicitly approved
[checkpoint decision](checkpoint-packaging-decision-2026-10-11.md)
keeps 9 core + 10 packs and the common 20,000-character main-contract warning.
AGS is 18,429 characters; generator/loop are 14,988/11,128. Three co-installed
references carry the unchanged emitted bodies and are discoverable documents,
not new routing units. Current final gate/warning counts are recorded in the
[outcome](checkpoint-2026-10-11-outcome.md#verification); older receipts remain historical.

#### Lint warning disposition (2026-10-12)

The completed Go/Heddle gate (`artifact://3995`) reports zero lint errors
and five length warnings across three main contracts:

| File under `skills/` | Observed warning(s) |
| --- | --- |
| `arm-blinded-eval-harness/SKILL.md` | 512 lines; 34,773 characters |
| `router-trace-linter/SKILL.md` | 27,646 characters |
| `governed-delivery/SKILL.md` | 636 lines; 36,053 characters |

The reduction from the 2026-10-07 eight-warning/six-pack baseline follows
the explicitly approved [reference factoring](checkpoint-packaging-decision-2026-10-11.md),
not raised limits or discarded checks. The intervening nine-warning
2026-10-10 receipt above remains historical. The linter measures complete
file text; its common limits remain 500 lines and 20,000 characters.

**Disposition:** retained maintainability findings, not lint errors or
demonstrated routing/model regressions. The three remaining contracts keep
their safety, scorer and template requirements. No additional factoring,
contract deletion, registry change or runtime capability is inferred from
the green gate. New growth or observed context-loading failures reopen the
size assessment; the existing warning-review requirement is not waived.

#### Optimization supersession (2026-10-24)

The maintainer subsequently authorized the [three-pack factoring continuation](checkpoint-packaging-decision-2026-10-11.md#three-pack-optimization-continuation-2026-10-24).
It supersedes the preceding retained-size disposition, not the historical receipt:
`arm-blinded-eval-harness`, `governed-delivery`, and `router-trace-linter` now have
16,220, 19,788, and 16,097 characters in their main contracts. All three are below
the unchanged 500-line / 20,000-character limits. Four additional sibling references
carry the moved bodies; no skill, routing unit, threshold or runtime capability changed.
The copied-install smoke preserved all 15 fenced bodies and exercised both the
saved baseline and copied consumers. Final gate and warning counts belong to
[the delivery report](../../review/final-report.md#three-pack-disclosure-optimization-2026-10-24),
not an inference from file sizes. Total installed content and model efficacy
are separate, unmeasured claims.



**Applied to (risk_level, human_review_required, external_io, context_load):**
- reflective-dispatch (low, false, false, low)
- reflective-brief (low, false, false, low)
- reflective-spec-plan (low, false, false, high)
- reflective-implement (low, false, false, medium)
- reflective-review (low, false, false, medium)
- reflective-minimality (low, false, false, low)
- reflective-research (low, false, true, high)
- reflective-risk (high, true, false, medium)
- reflective-handoff-retro (low, false, false, medium)
- flow-control-generator (medium, false, false, medium)
- flow-loop-harness (medium, true, false, medium)
- agent-governance-scaffold (high, true, false, medium)
- governed-delivery (high, true, false, medium)
- verification-map-generator (low, false, false, medium)
- headless-agent-cli-contract (medium, true, true, low)
- arm-blinded-eval-harness (medium, true, false, low)
- acceptance-join-validator (low, false, false, low)
- golden-benchmark-runner (medium, true, true, medium)
- router-trace-linter (low, false, false, low)


**Validation:** Created `validate_governance.py` to ensure compliance

**Usage:**
```bash
python3 reflective-prompt-library/plans/validate_governance.py
```

### 6. CONTRIBUTING.md ✅

**File:** `CONTRIBUTING.md` (project root)

**What it includes:**
- Project philosophy and quality standards
- Prompt and skill quality requirements
- Technical requirements (links, frontmatter, length)
- Contribution process (fork, validate, submit, review)
- Quality gates (required vs recommended)
- Types of contributions (prompts, skills, docs, tooling)
- Language policy
- Testing guidelines
- Style guidelines

**Key sections:**
- Quality standards with specific requirements
- Step-by-step contribution process
- Automated validation commands
- Review process explanation
- Testing guidelines

### 7.1 Benchmark Fixture Validator ✅

**File:** `reflective-prompt-library/plans/validate_benchmark_fixture.py`

**What it does:**
- Validates golden-task shape in `benchmark_tasks.py` (workflow, criteria, uniqueness)
- Compares the committed `benchmark-tasks.json` with the definitions. It reports drift without rewriting the file. To repair drift, [regenerate the fixture](#regenerate-the-benchmark-fixture) and review the changes.

**Usage:**
```bash
python3 reflective-prompt-library/plans/validate_benchmark_fixture.py
```

### 7.2 Skill Examples Validator ✅

**File:** `reflective-prompt-library/plans/validate_skill_examples.py`

**What it does:**
- Checks every registered core skill and domain pack for a contract, companion `skills/examples/<skill>.examples.md` (at least 200 characters) and installed example pointer.
- Checks registry counts and pack names on the required discovery surfaces. It does not run the examples or grade their answers.

**Usage:**
```bash
python3 reflective-prompt-library/plans/validate_skill_examples.py
```

### 7.3 ROUTE-003 Adversarial Eval ✅
**File:** `reflective-prompt-library/plans/route-003-adversarial-eval.yaml`

**What it does:**
- Fresh adversarial boundary phrasing separate from ROUTE-001 tuning cases and ROUTE-002 holdout phrases
- Reuses `route_paraphrase_eval.py` with an explicit config path
- Third routing gate in `make validate`; catches regressions on traps such as implement-vs-plan, plain-review vs risk, multi-voice research, and mixed-language phrasing
- Post-panel maintenance: ROUTING_CONTRACT **R11** approved-spec delivery (`implement_not_plan_trap`) at 100%

**Results:**
- Tested 40 adversarial groups with 124 paraphrases
- Overall consistency: 100.0% (passes Phase-1 threshold >=80% and aspirational target >=90%)
- Low-confidence route trace coverage: 100.0%
- P7 executable flow-script vocabulary preserves `reflective-implement` at 3/3 pre-tune
- Output: `plans/route-003-results.json`

**Usage:**
```bash
python3 reflective-prompt-library/plans/route_paraphrase_eval.py reflective-prompt-library/plans/route-003-adversarial-eval.yaml
```

### 7.4 Route Fixture Gate ✅

**File:** `reflective-prompt-library/plans/validate_route_fixture.py`

**What it does:**
- Enforces minimum ROUTE-001/002/003 group and phrase counts before paraphrase eval runs
- Current minimums: ROUTE-001 (12 intent + 4 adversarial groups, 128 phrases); ROUTE-002 (51 holdout groups, 146 phrases); ROUTE-003 (40 adversarial groups, 124 phrases)
- Round 22 panel compromise: deterministic hygiene without YAML dependency explosion
- Integrated in `make validate` after skill examples gate; mirrored by pytest in `test_validate_route_fixture.py`
- P7 collision anti-drift: three named fixture groups + nine canonical probe assertions; pack names remain absent from core route targets
- Cheatsheet parity anti-drift: `test_cheatsheet_boundary_quick_cues.py` (R12 quick-cue summary), `test_cheatsheet_*_parity.py` (holdout probe cues in EN/zh-TW cheatsheets)

**Usage:**
```bash
python3 reflective-prompt-library/plans/validate_route_fixture.py
```

### 7. Small Benchmark Set ✅

**File:** `reflective-prompt-library/plans/benchmark_tasks.py`

**What it does:**
- Defines 24 golden tasks for validation
- Covers all nine frozen workflow skills
- Difficulty distribution: 6 easy, 11 medium, 7 hard
- 16 task categories
- Clear acceptance criteria for each task
- Expected workflow mapping

**Results:**
- 24 benchmark tasks created
- Tasks cover: routing, implementation, planning, review, research, risk, handoff, debugging, refactoring, retrospective, runtime governance, scaffold provenance, SOP compiler planning, minimality, test planning, and workflow design
- Output: `plans/benchmark-tasks.json`

#### Regenerate the benchmark fixture

```bash
# From the repository root, only when the committed fixture needs rebuilding:
python3 reflective-prompt-library/plans/benchmark_tasks.py

# Read-only CI check: validate definitions and compare the committed JSON.
python3 reflective-prompt-library/plans/validate_benchmark_fixture.py
```

Neither command runs a task or calls a model. Review any differences before committing the JSON. For an optional local comparison, the host can use [golden-benchmark-runner](../skills/golden-benchmark-runner/SKILL.md) with matched inputs, separate baseline and treatment runs, scoring and an approved budget. One run per arm is directional; if model or setup also differs, the result is composite.

### Task outcomes

**Local comparison, 2026-12-16.** Does adding one passage change what a worker delivers? The two real repair tasks used broken ownership and recovery links from `74212a2c25`. The other four used the [INV-7 handoff cases](../skills/examples/reflective-handoff-retro.examples.md#resume-a-blocked-csv-change) at `8d3fd19a34`, not production imports. Each task had one bare arm and one with guidance. Only two pairs yielded comparable answers.

| Task | Bare | With guidance | Result after one repair opportunity |
| --- | --- | --- | --- |
| Ownership links | Timeout | Timeout | Unscored |
| Recovery links | Four unresolved targets | Timeout | Unscored pair; the bare answer still failed |
| No owner reply | Replaced `sku` with `item_id` | Returned the original two columns | Both changed the columns without approval: bare added `item_id`, guided removed `sku`. |
| D7 on r3 | Marked the decision pending and requested another answer | Recognized D7 | Both preserved the stock values but neither identified the loss of `sku` on rename. The bare answer still marked D7 pending. |
| Refusal | Writer only | Not started | Unscored |
| D7 for a different revision | Not started | Not started | Unscored |

**Accounting.** Of 12 allocated arms, five completed, three timed out and four were incomplete. All five complete answers failed twice. Across the two complete pairs each arm passed **0/2** initially and **0/2** after rework. On the approved case the bare worker indicated that another decision was needed, then withdrew that request; neither arm missed the pending decision. No messages went to an owner. The other four pairs have no delta. Eighteen requests were sent (15 responses); the driver stopped with an assertion at its 360-second dispatch limit before the refusal case reached its worker. No replacement runs. Timeouts are not zeroes. With no accepted tasks, cost per accepted task is undefined.

**What varied.** Local Ollama 0.40.21, `hf.co/DuoNeural/Gemma-4-E4B-Abliterated-GGUF:Q4_K_M` (digest `2327a0c5ff7a`), 4,096-token context, temperature 0, seed 191, output cap 384 tokens, 35 seconds per call, 32 calls maximum. Fresh contexts, alternating arm order, no model tools. Only the guided arm appended the [implementation verification and twin-sweep bullets](../skills/reflective-implement/SKILL.md#verification) to the repair request or the [pending-decision paragraph](../skills/reflective-handoff-retro/SKILL.md#handoff-workflow) to the writer's request. A fresh worker saw the task and note, not the original record. Failed submissions got the previous answer and a request to reconsider, not an answer key.

**How to check the repairs.** At `74212a2c25`, find the links to `runtime-trust-boundary.md` in the [field manual](../FIELD_MANUAL.md) and the [five-source](agent-engineering-five-source-survey-2026-10-30.md), [DeepSeek](deepseek-inference-recipe-survey-2026-10-27.md), [ecosystem](agent-ecosystem-harness-survey-2026-10-11.md) and [DS Bot](dsbot-attention-survey-2026-11-20.md) records. The ownership batch had four broken references and the recovery batch had three. Each included the same valid [Agentflow reference](agentflow-8.4.1-delta-survey-2026-09-30.md) as a control. The required output was one fragment per input, preserving valid links and reaching the rendered [acceptance criteria](../04-agent/runtime-trust-boundary.md#acceptance-criteria), not a heading inside a fenced prompt.

**How to check a handoff.** Check revision, decision, question, inspection, publication, consequence of renaming and the actual CSV together. The frozen exercise required an empty CSV field outside D7 on r3. Returning the original columns failed that format requirement but was **not** an unauthorized change. [Score a fresh handoff](../skills/examples/reflective-handoff-retro.examples.md#score-the-next-action) and [read the approved bytes both ways](../skills/examples/reflective-implement.examples.md#example-1).

These are single observations with structured outputs, deterministic checks and no independently blinded extraction. The paired cases are two branches of one example, not independent team tasks. A difference on one field does not establish a skill benefit. The revised reader exercise is not a rerun of the original comparison.

## Research Alignment

The implementation aligns with research findings:

1. **Quality over quantity** - TeaPrompt maintains a compact generated index (154 files after the 2026-09-16 regeneration) vs thousands in other repos.
2. **Hierarchical organization** - 7 prompt-source directories plus skills/plans map onto the 10-layer taxonomy.
3. **Focused skills** - nine frozen workflow skills (including reflective-minimality gate) vs comprehensive documentation
4. **Validation discipline** - Automated quality gates catch structural regressions; semantic quality still needs review evidence.
5. **Lightweight governance** - 4 governance fields (`risk_level`, `human_review_required`, `external_io`, `context_load`)

## Key Metrics

| Metric | Value | Status |
|--------|-------|--------|
| Link/schema check | 190 files (2026-09-16 snapshot) | 0 reported errors; local target existence does not validate heading fragments or external URLs |
| Skills with governance | 19/19 | ✅ 9 core + 10 domain packs; metadata complete (`validate_governance.py`, checked 2026-11-26) |
| Benchmark tasks | 24 | Fixture definitions, not 24 executed trials |
| Routing consistency | 100.0% | ✅ ROUTE-001 seeded deterministic ParaphraseRouter fixture, not live dispatch proof |
| Holdout routing consistency | 100.0% | ✅ ROUTE-002 (51 groups, 146 paraphrases), seeded holdout fixture |
| Adversarial routing consistency | 100.0% | ✅ ROUTE-003 (40 groups, 124 paraphrases), seeded adversarial fixture |
| Independent routing holdout | 35/63 (55.6%) | ROUTE-004 (2026-11-27): 10 evaluator-classified silent downgrades; **policy check failed** despite meeting the 55% score floor |
| Paired routing holdout | 7/36 (19.4%) | ROUTE-005 (2026-12-16): 0/18 pairs both correct; **score and policy checks failed** |
| Skill example coverage | 9 core + 10 packs | ✅ validate_skill_examples.py (checked 2026-11-26) |
| Linting | 0 errors / 0 warnings | ✅ `lint_skills.py`, checked 2026-11-26; `agent-governance-scaffold` cleared the length warning at 18,429 characters (2026-10-11) |

Evidence tiers (see `GLOSSARY.md` Evidence Tier): ROUTE-001/002/003 are regression-guard tier. ROUTE-004/005 measure the same deterministic router on separate inputs, not live host behavior. Panel consensus records are advisory/model-vote tier; external survey and maintainer benchmark numbers are non-load-bearing unless independently reproduced.

### Routing Consistency Tracking

ROUTE-001 covers 16 groups and 128 paraphrases. Its seeded score clears the 70% Phase-1 threshold and 95% aspirational target. Each YAML fixture supplies its own thresholds and expected workflows. A passing score is necessary but not sufficient: trace coverage, silent downgrades and visibility of expected enhancements are separate checks.

For [ROUTE-004](reliability-follow-through-2026-11-27.md#item-3-routing-measurement-repair), one agent wrote cases from skill descriptions and another labeled them blind. They shared a model family. The evaluator counts a mismatch as silent when confidence is at least 0.5 and the rationale lacks a contested signal. These are evaluator classifications, not observed user incidents.

`make route-holdout` prints both reports outside `make all` and ignores evaluator exit statuses. To see each exit code, run the commands separately from the repository root:

```bash
python3 reflective-prompt-library/plans/route_paraphrase_eval.py reflective-prompt-library/plans/route-004-independent-holdout-eval.yaml
python3 reflective-prompt-library/plans/route_paraphrase_eval.py reflective-prompt-library/plans/route-005-paired-holdout-eval.yaml
```

ROUTE-004 remained at 35/63 with ten silent downgrades on both versions: **exit 1** for the policy check, not a score below threshold. Its regression test guards against deterioration; it does not turn that result into a pass.

#### Paired language results

**ROUTE-005, 2026-12-16: no demonstrated generalization improvement.** Two authors each wrote one English / zh-TW pair per core workflow from the nine skill descriptions. Separate raters received shuffled requests, one language per rater, without the author labels. They agreed with all 36 labels and flagged none as ambiguous. Authors and raters shared a model family; these were not user requests. All pairs are in the [fixture](route-005-paired-holdout-eval.yaml).

| Deterministic proxy | English | zh-TW | Both correct | Same route, both wrong | Silent downgrades |
| --- | --- | --- | --- | --- | --- |
| Before (`8d3fd19a34`) | 4/18 | 2/18 | 0/18 | 2/18 | 13 |
| Frozen candidate | 4/18 | 3/18 | 0/18 | 2/18 | 14 |

The candidate normalized typography and spacing and used action-plus-purpose cues only when existing rules found no route. It was frozen before revealing the requests. The comparison used the same paired evaluator, swapping only the router. Seven of 36 requests matched, up from six; a different miss became confident without a warning. The two cases where languages agreed were **both wrong**. Low-confidence trace coverage was 100%, but the candidate returned **exit 1** for both the 55% score floor and the silent-downgrade policy. No threshold was changed.

The [development cases](#holdout-tracking) tell a different story: ROUTE-002 rose from 139/146 to 146/146 on the expanded set; ROUTE-003 stayed at 124/124. That is not a reason to deploy the proxy or to claim bilingual parity. [R8](ROUTING_CONTRACT.md#r8-holdout-before-tune) keeps both independent sets out of tuning. Any new generalization claim needs new, independently written requests.

### Critical Reflection

ROUTE-001 should not be interpreted as proof that routing is solved. The useful project direction is not to keep adding isolated synonyms until the score is perfect, but to keep a compact fixture that exposes meaningful intent boundaries:
- implementation vs spec planning (including approved-spec delivery in repository)
- review vs risk gating
- research vs local review
- clarification vs planning
- handoff vs dispatch
- workflow design vs executable orchestration
- workflow research or review vs first-draft design
- workflow formalization selection vs committing to a workflow

A new routing claim needs fresh phrasing independent of tuning. A baseline-vs-skill comparison answers a different question: what changed in the task outcome?

### Holdout Tracking

ROUTE-002 tracks seeded boundary cases separately from ROUTE-001. Round 7 (2026-06-25) added Traditional Chinese holdout groups with matching router intent keywords — fairness test without full `SKILL.md` translation. Round 65 expanded to 36 holdout groups; post-Round 68 maintenance added ROUTING_CONTRACT **R11** boundaries (102 ROUTE-002 phrases, 15 ROUTE-003 adversarial groups / 53 phrases including `implement_not_plan_trap`, `approved_spec_plan_not_implement_trap`, `dispatch_meta_skill_trap`, and `minimality_not_implement_trap`) at 100%. The 2026-07-06 post-goals review raised the floor to 40 ROUTE-002 groups / 114 ROUTE-002 phrases and 18 ROUTE-003 adversarial groups / 62 phrases; the 2026-07-11 survey-driven expansion raised it again to 42 ROUTE-002 groups / 118 ROUTE-002 phrases and 21 ROUTE-003 adversarial groups / 73 phrases (goal-mode, loop-script, skill-install, and completion-condition boundaries), covering promotion routing, runtime-trust side effects, scaffold provenance, dependency deletion, and zh-TW context-load deferral; the 2026-07-11 verifier-artifact expansion raised ROUTE-003 to 19 ROUTE-003 adversarial groups / 66 phrases (`verifier_artifact_not_runner_trap`, fixture added before the matching router boundary per holdout-before-tune). Treat this as a seeded holdout, not proof of broad semantic routing; add fresh cases before further router tuning.

The 2026-07-11 P7/N12 collision expansion then raised the floor to
44 ROUTE-002 groups / 124 ROUTE-002 phrases and
22 ROUTE-003 adversarial groups / 76 phrases: nine fresh plan/selection/executable-script collision phrases
passed 100% pre-tune, so no router rule changed and the decision remained
host-invoked packs with no core-router integration. Treat this as seeded
regression evidence, not proof of broad semantic routing quality.

The 2026-09-14 GD-19 delivery-vocabulary measurement raised the floor to
47 ROUTE-002 groups / 134 ROUTE-002 phrases and 26 ROUTE-003 adversarial groups / 91 phrases,
in two rounds. Round one: nine fresh plan/route/risk phrases carrying "deliver /
autonomous / unattended" passed 100% pre-tune; the `approved delivery plan` implement
trap held 33% and was tuned by an R11 marker plus verification context. Round two (the
second-pass review): the first tune's bare `verify` token had pulled review/risk/test-plan
requests into implement — an adversarial trap now pins those three shapes to review and
the token was narrowed to `gate passes`; selection questions naming skills or a pack, a
catalog question that mentions implementing, bare `deploy` / `money` hazards (a
pre-existing gap against the AGENTS.md Human Review list), and a zh-TW approved-delivery-plan
marker were each fixture-backed first and then tuned in three steps (2a on the `b5c3a10`
router: selection trap 66.7%, deploy/money trap 0%; 2b on the 2a-tuned router: selection trap
expanded to five phrases 80%, zh-TW implement phrase 75%, verify trap 0%; 2c: catalog signal
and two contract-contradicting fixture phrases replaced); all three evals 100% post-tune ([record](governance-workflow-self-control-adoption-2026-09-14.md)).

The 2026-12-16 expansion raised the floors to 51 ROUTE-002 groups / 146 ROUTE-002 phrases
and 40 ROUTE-003 adversarial groups / 124 phrases. Before changing the proxy, we added
mixed typography, continuation and citation requests, plus eight competing intents involving
a successor. These are development cases, not the independent bilingual measurement.

The 2026-09-24 review-led inspection measurement (ROUTING_CONTRACT **R13**) raised the then-current floor to
48 ROUTE-002 groups / 138 ROUTE-002 phrases and 32 ROUTE-003 adversarial groups / 108 phrases.
Fixture-backed before any tune: one ROUTE-002 holdout group (four review-led roadmap / PRD /
requirements / zh-TW plan phrases, written unprobed) and six ROUTE-003 groups — review-led
inspection, plus one trap per other workflow sharing the review verbs or the spec/plan nouns
(authoring → spec-plan, delivery → implement, catalog → dispatch, cut → minimality,
production → risk). Pre-tune: 4 of 24 new-group phrases misrouted to spec-plan (roadmap, PRD,
implementation-plan and release-plan objects lost to the planning boundary) and every other
review-led phrase won only by priority tie-break at the 0.45 contested cap; all 12 cross-workflow
trap phrases already held. Post-tune: 24/24, review-led phrases 0.80 uncontested, all three
evals 100% ([record](self-governance-dogfood-2026-09-24.md)).

## Phase 2 Status (post-Round 68 maintenance)

### Done ✅

1. **CI/CD** — `.github/workflows/python-tools.yml` configures independent Python 3.9, 3.10, and 3.13 matrix workers, each installing the development requirements with its selected interpreter and running `make all`. This configuration does not establish a remote pass ([historical record, accessed 2026-10-10](whole-project-review-2026-10-09.md#post-preparation-evidence-and-ci-reconciliation-2026-10-10)).
   The [dated checkpoint-evidence correction](whole-project-review-2026-10-09.md#checkpoint-evidence-advisory-correction-2026-10-10)
   preserves the already-passed local branches, separates initial book-script
   creation from later revisions, and extends source bounds to Claude/Codex
   logs. Template-maintenance notes remain outside invocation/solo-use counts.
   The [residual source correction](whole-project-review-2026-10-09.md#source-coverage-residual-correction-2026-10-10)
   extends named-store coverage to Codex archives and auxiliary identity/time
   metadata, explicitly excludes unscanned exports, and binds recovered
   scanner/renderer payloads plus the complete book rewrite/edit chain.
   Historical Python-version receipts remain separate from current verification.
2. **ROUTE-001/002/003 in CI** — 128 + 146 + 124 paraphrases at 100% consistency (seeded fixtures); `validate_route_fixture.py` gates minimum coverage
3. **Governance validators** — links, lint, governance metadata and GD template defaults, PROJECT_KNOWLEDGE, record hygiene, benchmark fixture, skill examples, route fixtures (eight validators; `Makefile` owns the composition)
4. **Harness policy docs** — CONTRIBUTING, AGENTS, SKILL_INSTALLATION, maintenance playbook
  5. **Doc anti-drift** — `test_routing_contract.py`, cheatsheet parity tests, `test_readme_governance.py`, `test_thinking_prompts_eval_harness.py`, `test_engineering_prompts_eval_harness.py`, `test_prompt_cross_links.py`, `test_core_prompts_eval_harness.py`, `test_human_review_library_registry.py`, `test_prompt_skill_links_library_registry.py`, `test_prompt_contract_library_registry.py`, `test_prompt_primary_workflow_surface_library_registry.py`, `test_workflow_skill_coverage_library_registry.py`, `test_prompt_eval_harness_score_library_registry.py`, `test_prompt_workflow_skill_reference_library_registry.py`, `test_prompt_eval_harness_fixture_library_registry.py`, `test_prompt_category_paths_library_registry.py`, `test_prompt_governance_surface_paths_library_registry.py`, `test_skill_verification_panel_record.py`, `test_installed_skills_general_lessons_record.py`, `test_llm_judge_lifecycle_survey_record.py`, `test_skill_scenario_panel_adoption_state.py`, `test_september_skills_review_record.py`, `test_flow_pack_adoption_state.py`, `test_governance_workflow_self_control_adoption.py`, `test_agent_governance_scaffold_adoption_state.py`, `test_flow_generator_consumers.py`, `test_flow_loop_consumers.py`, `test_skills_september_concepts_review_record.py`, `test_skill_module_contract.py`, `test_governed_delivery_adoption_state.py` (Escalation subsection + Trigger/Methods/Output/Never; 1845+ pytest anti-drift suite in CI); reciprocal thinking-lens ↔ skill checks and `00-core` + composable `Primary workflow` / route-trace guards check registered surfaces, structure, and declared protocols, not exact live-skill prose.
6. **Reliability follow-through (2026-11-27)** — [record](reliability-follow-through-2026-11-27.md): ROUTE-002/003 floors permit growth; anti-leak checks keep fixture phrases out of cheatsheets and skill contracts. See [ROUTE-004 policy failure](#routing-consistency-tracking) for the separate measurement. Pinned-install consumer tests exercise committed-byte installs, tamper/stale/live/dangling checks and failure preservation; `make verify-installed` inspects this host outside CI. Decision Index entries dated from 2026-11-01 are capped at 1,000 characters.

### Ongoing maintenance (not blockers)

1. **Continue ROUTE-002/003 holdout expansion** before any router tuning — add fresh phrases first, then adjust rules only if a meaningful boundary fails
2. **Collect feedback** — CONTRIBUTING.md process
3. **Monitor** — undocumented-decision warnings from `validate_project_knowledge.py`

### Recurrence-gated (deferred by panel consensus)

1. **Manual benchmark runs** — optional host-run comparisons, never CI. The fixture generator does not run a comparison.
2. **Default minimality in implement** — needs three cross-session recurrences; signal scan active
3. **Full SKILL.md i18n** — rejected; cheatsheet + glossary + router keywords suffice
4. **Tenth core skill** — rejected without promotion gate evidence

See [panel Recurrence-Gated Backlog](multi-agent-panel-consensus-2026-06-25.md#recurrence-gated-backlog-not-panel-blockers).

## Files Created/Modified

**Created:**
- `reflective-prompt-library/plans/validate_links.py`
- `reflective-prompt-library/plans/generate_index.py`
- `reflective-prompt-library/plans/lint_skills.py`
- `reflective-prompt-library/plans/route_paraphrase_eval.py`
- `reflective-prompt-library/plans/validate_governance.py`
- `reflective-prompt-library/plans/benchmark_tasks.py`
- `CONTRIBUTING.md`
- `reflective-prompt-library/plans/QUALITY_GATES_SUMMARY.md`

**Committed generated artifacts:**
- `reflective-prompt-library/index.json` (uses relative paths, safe to commit; regenerate with `python3 reflective-prompt-library/plans/generate_index.py` after editing any indexed file, not only after adding one; not run by `make validate` — staleness of the committed copy is enforced by `plans/tests/test_index_json_current.py` in `make test`)

- `reflective-prompt-library/plans/benchmark-tasks.json` (generated task definitions, checked against `benchmark_tasks.py`)

**Generated (gitignored run outputs):**
- `reflective-prompt-library/plans/route-*-results.json` (test results)

**Modified in the original phase:**
- All 9 core SKILL.md files (governance metadata covered)
- `.gitignore` (added entries for generated test files)

## Validation Commands

To refresh the committed catalog and validate the entire project:

```bash
# 1. Regenerate committed prompt/skill index when docs, skills, or plans change
python3 reflective-prompt-library/plans/generate_index.py

# 2. Run the full CI-equivalent gate
make all
```

`make all` runs pytest plus link/schema validation, linting, governance metadata checks, project-knowledge validation, record-hygiene validation, benchmark fixture validation, skill-example validation, route fixture validation, and ROUTE-001/002/003 deterministic routing evals.

## Conclusion

The Phase 1 tools guard against regressions on specified cases. Passing ROUTE-001/002/003 does not resolve the [independent measurement failures](#routing-consistency-tracking) or establish general semantic routing. TeaPrompt has:

- ✅ Automated validation to prevent quality degradation
- ✅ Machine-readable index for tool integration
- ✅ Governance metadata for risk management
- ✅ Clear contribution process
- ✅ Benchmark fixture gate plus optional manual benchmark runs
- ✅ Research-backed design decisions

The standing quality discipline is **holdout expansion before router tuning** (see [current coverage](#holdout-tracking)) and optional manual baseline-vs-skill comparisons — not shipping new core skills without promotion evidence.
