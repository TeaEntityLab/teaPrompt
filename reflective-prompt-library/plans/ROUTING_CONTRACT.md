# Routing Contract

## Purpose

Define fairness and observability requirements for task routing so equivalent user intent receives equivalent quality.

## Core Rule

```text
Same intent, same route; same risk, same rigor; uncertain route must be visible, not silent.
```

## Contract Scope

This contract applies to:

- Skill/workflow routing.
- Rigor and enhancement selection.
- Low-confidence fallback behavior.
- User-visible route trace output.

## Normative Terms

- Intent signal: semantic evidence of user goal; not an exact keyword match.
- Canonical route: normalized workflow target selected by the router.
- Rigor: depth level of validation and review for the routed task.
- Enhancement: optional checks such as tests, security review, or performance review.
- Silent downgrade: equivalent intent routed to lower quality without explicit visibility.

## Requirements

### R1: Intent Normalization

- The router must normalize user phrasing to a canonical intent before applying trigger cues.
- Trigger cues are examples, not required wording.

### R2: Fairness by Phrasing

- Equivalent intent should map to the same canonical route.
- Keyword fast paths are allowed but cannot be the sole route decision signal.

### R3: Rigor Consistency

- Equivalent risk and intent should receive equivalent rigor.
- If rigor differs, the route trace must explain why.

### R4: Risk-based Default-up

- If confidence is low and risk is low, prefer a visible default-up over silent downgrade.
- If confidence is low and risk or cost is high, run a lightweight intent probe before execution.
- High-risk or irreversible work must route through Human Review gates.

### R5: Route Observability

- Every uncertain route must include a route trace:
  - Canonical intent
  - Selected workflow
  - Confidence level
  - Enabled enhancements
  - Available but disabled enhancements
  - Reason for downgrade or escalation

### R6: Cost Governance

- Cost controls may change depth, but must not silently reduce baseline quality for equivalent intent.
- Cost-based fallback decisions must be explicit in route trace.
### R7: Context Load Deferral

- Skills declare `context_load: low|medium|high` in frontmatter.
- At Strictness `L1`–`L2`, hosts may defer `high` context_load skills when a smaller workflow still satisfies intent.
- Deferred skills must appear in route trace under available enhancements with rationale.
- Deferral is not a silent downgrade: equivalent high-rigor intent must still receive equivalent outcomes or an explicit escalation path.


### R8: Holdout-before-tune

- Add fresh ROUTE-002 holdout and ROUTE-003 adversarial phrases **before** tuning
  `route_paraphrase_eval.py` keyword or boundary rules.
- `validate_route_fixture.py` enforces minimum group and phrase counts in CI.
- Holdout expansion is maintenance, not proof of broad semantic routing.
- A tune on a token that another workflow can also use is fixture-backed first by one
  adversarial group per *other* workflow sharing it; a passing fixture set bounds the phrases
  in it, not the phrase space.
- Every probed phrase is recorded: a phrase that fails pre-tune is fixture-backed or written
  down with its reason, never replaced by one that passes.
- A fixture phrase must not appear verbatim in a routed surface (cheatsheets, skill
  files), because a phrase present in the routing surface is no longer held out;
  `plans/tests/test_cheatsheet_boundary_parity.py` enforces this for both.
- ROUTE-004 (`route-004-independent-holdout-eval.yaml`) is an independent holdout: one agent
  wrote it from the nine skill descriptions alone and a second agent labeled it blind. It is
  report-only (`make route-holdout`) and never a tuning target; a miss there is recorded, not
  fixed with its keywords. `test_route_004_independent_holdout.py` guards its pre-tuning
  baseline (35/63) as a floor and keeps its phrases out of every routed surface and fixture.
- [ROUTE-005](route-005-paired-holdout-eval.yaml) applies the same report-only separation
  to matched English and zh-TW requests. The candidate was frozen before the requests were
  revealed. [Paired results](QUALITY_GATES_SUMMARY.md#paired-language-results) distinguish
  choosing the same workflow twice from choosing the correct workflow twice. Neither
  independent set is a source of new routing cues.

### R9: Production-negation and plan-only boundaries

- Phrases that **negate** production risk (e.g. "not production deploy", 不是正式環境風險)
  must not auto-route to `reflective-risk` when the user requests plain code review.
- Planning-only requests with explicit no-code context route to `reflective-spec-plan`,
  even when incidental words like "change" appear in "code changes".
- Add holdout cases for these boundaries before tuning router keyword lists.

### R10: Brief-before-plan

- Phrases that scope goals, assumptions, or stakeholder alignment **before** PRD/ticket artifacts route to `reflective-brief`, not `reflective-spec-plan`.
- Skill-catalog questions (which skill handles X) route to `reflective-dispatch`, not execution workflows.

### R11: Approved-spec delivery

- Phrases that request **implementing or landing an approved spec in the repository**
  route to `reflective-implement`, not `reflective-spec-plan`, even when the word `spec` appears.
- Plan-only variants (tickets, rollout, or acceptance criteria with explicit no-code context)
  still route to `reflective-spec-plan`.
- Add ROUTE-003 `implement_not_plan_trap` holdout phrases (including mixed zh-TW + English approved-spec delivery) before tuning this boundary.
- Pack vocabulary never changes a core route (GD-19, measured 2026-09-14): "deliver / autonomous / unattended"
  phrases route on their core intent (plan → `reflective-spec-plan`, selection → `reflective-dispatch`,
  hazard → `reflective-risk`). An **approved delivery plan** (EN or zh-TW marker) handed to an implement/land
  verb with repository context, or with landed-change verification context (`gate passes`, `tests pass`,
  `run the tests`, `gate checks` — never bare `verify`, which also names review and test-plan intent), is an
  approved-spec delivery paraphrase and routes to `reflective-implement`. A catalog question ("which skill
  should implement …") stays with `reflective-dispatch`. ROUTE-003 `delivery_vocab_implement_not_plan_trap`,
  `delivery_vocab_route_not_plan_trap`, and `approved_spec_verify_not_implement_trap` fixture-back those boundaries.

### R12: Boundary quick-cue summary

- `SKILL_TRIGGER_CHEATSHEET.md` and `.zh-TW.md` include a **curated** boundary quick-cue block
  before the per-skill sections. It summarizes high-confusion ROUTE-002 holdout and ROUTE-003
  adversarial traps; it is not an exhaustive list of all holdout phrases.
- When adding a new routing boundary (R8–R11 pattern), update holdout fixtures and per-skill
  trigger cues first; add a quick-cue bullet only when the trap is frequent enough to merit
  top-of-page visibility.
- Anti-drift: `plans/tests/test_cheatsheet_boundary_quick_cues.py` guards marker labels and
  probe-linked snippets in the quick-cue block; `test_cheatsheet_*_parity.py` guards full
  cheatsheet coverage.

### R13: Review-led inspection of an existing artifact

- Phrases that **open with a review verb** (review, critique, audit, examine, check, 審查, 檢查)
  and name an existing spec / plan / PRD / roadmap / requirements artifact route to
  `reflective-review`: the artifact is the object under inspection, not a requested deliverable,
  so the planning boundary's "delivery artifact requested" boost does not apply.
- Authoring (draft, write, turn into tickets, no-code / planning-only), repository delivery
  (in the repository, land, run the tests), catalog questions (which skill), minimality
  vocabulary, and production / security hazards keep their own routes.
- ROUTE-002 `review_led_artifact_holdout` and the ROUTE-003 `review_led_*` groups fixture-back
  this boundary, one trap per other workflow sharing the verbs or nouns (R8).


## Router Output Contract

Use this minimal output shape for routing responses:

```markdown
Mode:
Strictness:
Goal:
Assumptions:
Workflow:
Route Confidence:
Enhancements Enabled:
Enhancements Available:
Human Review:
Next Action:
```

## Failure Modes

- Intent routing failure: equivalent intent maps to different canonical routes.
- Quality enhancement failure: equivalent rigor requests get different enhancement stacks.
- Observability failure: route decisions or downgraded capabilities are hidden.
- Default policy failure: low confidence silently defaults to lower quality.

## Acceptance Criteria

- Route consistency: aspirational target ≥95%; Phase-1 threshold: ≥70%; current measured: 100.0% on ROUTE-001 (seeded deterministic fixture — regression-guard tier, not semantic routing proof; see QUALITY_GATES_SUMMARY.md).
- All low-confidence routes emit route trace fields.
- No silent downgrade events in sampled routing runs.

## Related Artifacts

- `plans/code-followups-plan.md` (`ROUTE-001`)
- `plans/route-001-paraphrase-eval.yaml`
- `plans/route-002-holdout-eval.yaml`, `plans/route-003-adversarial-eval.yaml`
- `skills/reflective-dispatch/SKILL.md`
- `skills/SKILL_TRIGGER_CHEATSHEET.md`, `skills/SKILL_TRIGGER_CHEATSHEET.zh-TW.md`
- `plans/tests/test_cheatsheet_boundary_quick_cues.py`, `plans/tests/test_cheatsheet_*_parity.py`
