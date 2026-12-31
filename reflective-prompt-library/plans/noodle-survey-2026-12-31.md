# Did the merge wait for approval? A Noodle survey (2026-12-31)

> **Status:** Reference only. The [Test Designer example](../02-engineering/test-designer.md#did-the-merge-wait-for-approval) follows one change through approval. No Skill, routing, installation or runtime change.

Two revisions of Noodle have the same rule for automatic merges and the same unit test for that rule. Only one of the two completion paths asks the rule what to do. How would a test tell them apart without passing a system that never merges anything?

## Evidence Actually Checked

### Which version consults the rule?

The [v0.1.5 release](https://github.com/poteto/noodle/releases/tag/v0.1.5) dates to March 3. The [tag](https://github.com/poteto/noodle/blob/eaa1d5cce36f73e33e81d4855bb2fc47e33d0b24/VERSION) and [reviewed main](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/VERSION) both say `v0.1.5`. The [version command's helper](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/version.go#L9-L26) prefers the embedded value (checked 2026-12-31). The label cannot identify which code ran.

[Supervised mode](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/concepts/modes.md#supervised) promises human approval before merge. Comparing the two source trees, the [mode helper](https://github.com/poteto/noodle/blob/eaa1d5cce36f73e33e81d4855bb2fc47e33d0b24/internal/mode/gate.go#L27-L32) and [mode test](https://github.com/poteto/noodle/blob/eaa1d5cce36f73e33e81d4855bb2fc47e33d0b24/internal/mode/mode_test.go#L11-L55) are unchanged: only `auto` permits automatic merge (checked 2026-12-31).

Hold the input fixed: a successful, non-scheduler stage in `supervised` mode, no blocking message, local commits to merge. Follow `handleCompletion` on the normal success path:

| Source | What happens next |
| --- | --- |
| [Tag `eaa1d5c`](https://github.com/poteto/noodle/blob/eaa1d5cce36f73e33e81d4855bb2fc47e33d0b24/loop/cook_completion.go#L114-L143) (checked 2026-12-31) | Calls `completeWithMerge` without consulting `CanAutoMerge`. Entering this path does not prove Git succeeded. |
| [Main `82d2921`](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/cook_completion.go#L116-L153) (checked 2026-12-31) | Consults `CanAutoMerge` and parks the order for review. A [separate merge command](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/control_review.go#L12-L74) acts on a pending order. |

The [March 5 fix](https://github.com/poteto/noodle/commit/b03265715d17d34dcd780bd691424f67c0cd28cf) identifies the missing control-flow check. In [issue #21](https://github.com/poteto/noodle/issues/21), one user reports immediate merge with a Homebrew install and a wait followed by a successful merge command with a build of `82d2921` (checked 2026-12-31). The [tap formula](https://github.com/poteto/homebrew-tap/blob/11080753c9125b9bb0cbfb79a80b0d4a948bbfc6/Formula/noodle.rb) selects release archives; it cannot identify the bytes on a particular machine.

### What does zero merges tell us?

The [main loop tests](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/loop_merge_reconcile_test.go#L163-L333) use a mock runtime and a fake worktree (checked 2026-12-31). These are assertions read in source, not observed results:

| Stage and mode | Expected merge calls | Other assertions |
| --- | ---: | --- |
| Execute with changes, `auto` | 1 | No pending review. |
| Execute with changes, `supervised` | 0 | Order 42 awaits merge approval for that mode; its stage in `orders.json` is still active. |
| Review without changes, `auto` | 0 | No pending review; order 42 leaves the active file. |

The last case also changes the stage type. None of these three tests follows a real Git ref through approval. A [blocking stage message](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/cook_completion.go#L165-L183) or a [merge conflict](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/cook_merge.go#L134-L160) can also leave an order waiting (checked 2026-12-31). Check the reason.

[Stage completion can precede queueing](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/cook_completion.go#L144-L151), and [enqueueing can return before Git runs](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/cook_completion.go#L187-L208). The [local merge implementation](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/worktree/commands_merge.go#L16-L97) can return success with no commits or rebase before merging (checked 2026-12-31). A rebase can rewrite commit IDs. The example deliberately fixes the base and permits only a fast-forward. With rewriting, specify which transformation is allowed and verify the resulting change against the reviewed one. The example's exact-revision requirement is not a claim about Noodle.

### Could a later test prevent this merge?

The [cookbook](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/docs/cookbook/multi-stage-pipeline.md#how-the-pipeline-runs) describes one worktree passing from execution to test, then deployment if tests pass. The [local worker](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/cook_spawn.go#L43-L90) instead requests a [name containing the stage index](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/util.go#L59-L63) (checked 2026-12-31).

Take an already valid sequential order in `auto`. A [mergeable stage enters `merging`](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/internal/reducer/reducer.go#L190-L232). That [counts as busy](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/internal/state/state.go#L181-L187) for [dispatch](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/internal/dispatch/dispatch.go#L43-L116); [merge completion](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/internal/reducer/reducer.go#L532-L566) finishes that stage (checked 2026-12-31).

[INFERENCE] The test stage can be early enough to stop deployment but too late to prevent the preceding local merge. If a project requires tests **before integration**, withhold a passing result for the candidate and check that the integration branch never moves. A stopped deployment alone cannot pass that check. No push or deployment was observed.

### What did the scheduler actually propose?

A nonempty [`schedule` field](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/skill/frontmatter.go#L10-L19) makes a Skill eligible for [registration](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/internal/taskreg/registry.go#L30-L52). The scheduler sees its text in a [list of tasks](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/schedule.go#L342-L360), not as an executable precondition (checked 2026-12-31). The model proposes work in `orders-next.json`; the Go loop reads and processes it.

Three ways to get no work have different explanations:

- **Rejected input.** The [multi-Skill example](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/examples/multi-skill/.agents/skills/schedule/SKILL.md#L9-L35) includes `status`, `task_key`, `skill` and `provider`. The [reader](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/orders.go#L302-L327) calls a [strict decoder](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/internal/orderx/compact.go#L10-L111) that rejects unknown fields. Named stages use `do`, optionally `with` for the provider. Copying the example literally would fail; actual model output is unknown (checked 2026-12-31).
- **Accepted empty proposal.** `{"orders":[]}` requests no new orders. The reader counts incoming orders before checking registered task names.
- **Nonempty proposal, missing work.** [Normalization](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/internal/orderx/orders.go#L204-L244) can remove an unresolved stage while keeping valid siblings. The [upstream test](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/order_audit_test.go#L224-L312) uses two separate orders (checked 2026-12-31). For a mandatory review, inspect the stages left in the same order after normalization, not just the JSON that went in.

[Issue #8](https://github.com/poteto/noodle/issues/8) reports a downstream conflict between project policy and generic scheduling instructions. [PR #20](https://github.com/poteto/noodle/pull/20) proposes limiting automatic scheduler order creation in manual mode, not dispatch of already queued work (checked 2026-12-31). Neither establishes a fix for the supervised merge path.

### Can an empty decision wake the scheduler again?

[Issue #7](https://github.com/poteto/noodle/issues/7) reports at least 113 empty proposals in 170 scheduling sessions in one downstream project on `eaa1d5c` (checked 2026-12-31). These are the reporter's counts, not a measurement of other projects or a cost estimate.

At `82d2921`, [an empty proposal starts a five-minute cooldown](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/loop_cycle_pipeline.go#L46-L65), but [a changed snapshot clears it](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/loop_cycle_pipeline.go#L257-L284). The [snapshot comparison](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/mise/builder.go#L94-L123) ignores generation time but includes [completion history](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/summary.go#L78-L123). The [event reader](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/mise/builder.go#L197-L216) starts *after* the last `schedule.completed` event (checked 2026-12-31).

[INFERENCE] A [scheduler session](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/schedule.go#L189-L205) can change [its own history](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/cook_completion.go#L69-L86) and prompt another decision. It need not always do so: the [order creation path](https://github.com/poteto/noodle/blob/82d2921c52370f23f29086de81ccfb600939c037/loop/loop_cycle_pipeline.go#L207-L243) can return idle on an empty backlog, or find a scheduler already active (checked 2026-12-31). Creating an order is not dispatching a session.

**Proposed check, not observed behavior.** Start after an accepted empty decision with unchanged, blocked backlog items, spare capacity and no scheduler running or queued. Across two cooldown windows, change only the scheduler's history: expect no new scheduling session. Then add one actionable item: expect one new scheduling session, not one per poll. Count actual starts, not orders. A scheduler that never wakes fails the second half.

## Panel Consensus

Four parallel reviewers shared the same source packet. One agreed as proposed; three agreed with changes. They are four critiques, not four independent reproductions. **Study** how the caller applies the rule. **Reproduce** on the exact build before relying on it. **Adopt** only the approval example. **Deploy:** not assessed.

### Required Wording Changes

| Perspective | Verdict | Question that changed or constrained the answer |
| --- | --- | --- |
| Release evidence | AGREE | Which build ran? Cite the two callers and the fix; keep #21 separate from binary provenance. |
| Test design | AGREE WITH CHANGES | Could an in-flight merge look parked? Require the approval reason, a settled queue and the actual branch history. |
| Scheduler reliability | AGREE WITH CHANGES | Is silence the observed behavior or the desired one? Label the paired check as a proposal and distinguish rejection from an empty decision. |
| Documentation scope | AGREE WITH CHANGES | What is missing from existing examples? Keep only the same candidate on both sides of approval in Test Designer. |

### Shared Findings

[NOCA](../AGENT_KNOWLEDGE_CONSTRAINTS_AND_ACCEPTANCE.md#worked-reference-was-the-limit-enforced) already distinguishes attempts from effects. [Shadow replay](../02-engineering/test-designer.md#shadow-replay-verify-parity-and-side-effects-separately) already checks who wrote the charge. The added question is temporal: **can the very change that was held proceed once approved, and only then?**

### Disagreements / Residual Risks

The scheduling reviewer favored a second worked check and predicted a new dispatch on every completion. The idle return above rules out that generalization. The documentation reviewer favored cutting the overlap with the [loop's progress detector](../skills/flow-loop-harness/SKILL.md#loop-anatomy). Detecting progress after a worker runs and deciding whether to start another scheduler are different questions. Keep the latter here, not in the reusable prompt.

This was a source and assertion review, not an installation, an upstream test run, a test of the review UI or a comparison of cost and acceptance rates. The usefulness of the example to readers remains unmeasured.

## Candidate Adoption Ledger

| ID | Candidate | Decision and evidence | Reopen when |
| --- | --- | --- | --- |
| NDL-DOC1 | Test both sides of merge approval | Adopted as one [optional example](../02-engineering/test-designer.md#did-the-merge-wait-for-approval). The helper stayed the same while its caller changed. | Another example distinguishes early, stuck and wrong-revision merges just as well. |
| NDL-DOC2 | Add scheduler and proposal checks to Test Designer | Research only. Neither the downstream report nor the example mismatch shows a local scheduler defect. | A local workflow needs to distinguish a quiet scheduler from a stalled one. |
| NDL-RULE1 | Add scheduling metadata or a Skill | Not adopted. [Workflow design](../skills/reflective-spec-plan/SKILL.md) already asks who controls each transition. | Repeated local failures expose a gap in that contract. |
| NDL-RUN1 | Integrate the Noodle runtime | Not adopted. [Enforcement belongs to the host](../skills/governed-delivery/SKILL.md). | An owner requests a separate evaluation with a concrete local need and a traceable build. |

## Falsifiability

Keep the helper intact but omit its call. The supervised case must fail before approval even if the final files look right. Disable merging entirely: both automatic integration and release after approval must fail. Replace the candidate with another commit containing identical files: its commit ID must not pass the fast-forward example. If the checks accept any of these, they do not establish the stated boundary.
