# Agent Knowledge, Constraints, and Acceptance

Language: English

> **Status: non-authoritative reference.** A question-led synthesis of the [Lauren Tan source survey and follow-through](plans/agent-trust-pyramid-survey-2026-11-15.md#follow-through-pruning-prose-without-losing-navigation), not a new prompt, Skill, operating rule, or runtime guarantee. Source checks and version pins remain in that record; the interpretation below is not experimental validation.

This reference connects questions that are easy to conflate: what an agent needs to know, how it finds that knowledge, which properties a host can enforce, and what makes a result acceptable and authorized.

## Separate responsibilities

| Responsibility | What it contributes | What it does not establish |
| --- | --- | --- |
| Knowledge and navigation | Current facts, source identity, relationships, and paths to relevant material | That a source was loaded or correctly used |
| Scoped guidance | Intent, preferences, exceptions, and judgment where a mechanical rule is insufficient | Product requirements or permission inferred from repeated preferences |
| Enforced constraints | Properties a particular API, type system, check, or receiving service actually prevents or rejects | That the chosen constraint matches every legitimate requirement |
| Verification | Observed results for named properties, inputs, and failure paths | Complete coverage, an independent oracle, or general safety |
| Acceptance | A result meeting the task's criteria and the host product's current postconditions | Permission to perform the action that produced it |
| Authorization | A valid grant for the actor, action, resource, and scope | Correctness or usefulness of the result |

These are responsibilities, not a fixed execution sequence. Authorization can be needed before an action, regardless of whether later checks pass. Green CI, a completed run, and an approving reviewer are different observations. A reviewer who did not write the code can still share the author's mistaken specification or blind spot. Formal verification establishes modeled properties under assumptions, not an automatic correspondence to the entire product.

The existing [runtime trust boundary](04-agent/runtime-trust-boundary.md) (§2a) owns the acceptance and authority distinctions; this reference does not replace it.

## Reduce context without deleting knowledge

[INFERENCE] A small root entry with relevant material available on demand can reduce repeated loading while preserving access. It can also fail when signposts are misleading, indexes are stale, or directory containment hides cross-module dependencies. There is no established universal hop count or token budget here.

Discoverability, launch-time injection, files opened during a run, and correct use are separate observations. A file never opened on a routine task might be irrelevant to that task, injected through another channel, or necessary only during an incident. Opening a file does not prove understanding; succeeding without following a particular index path is still success.

The [context-engineering lens](03-context/context-engineering.md) covers selective reads and canonical task artifacts. Navigation makes knowledge reachable; a verifier checks a result. Neither substitutes for the other.

## Compare one decision at a time

A full-guidance / domain-only / minimal-root A/B/C comparison changes bundles. It can compare those bundles in that setup, but cannot attribute the difference to every individual file, sentence, or Skill. The [source record](plans/agent-trust-pyramid-survey-2026-11-15.md#follow-through-pruning-prose-without-losing-navigation) preserves the proposal and its limits: the checked posts and PR do not report behavioral A/B/C scores, and the shipped procedure is not proof that pruning helps.

The following are diagnostic comparison designs, **not executed results or a required campaign**:

| Decision | What changes | What remains comparable |
| --- | --- | --- |
| Remove one named text unit | Presence of that text only, after its replacement enforcement exists | Enforcing code, checks, readable knowledge, model, tools, and tasks within the text's declared trigger |
| Change a navigation signpost | Whether root guidance points to an index | Search tools and readable index/leaf documents; fresh path-given sessions can diagnose discovery separately from use |
| Split work across sessions | Single-session versus coordinator/fresh-worker arrangement | Task and acceptance, model/tool setup, and total resource envelope including handoff, rereading, integration, and review |
| Evaluate a model upgrade | Model identity only | Frozen task, prompt, tools, permissions, and acceptance; harness improvements are separate changes |

Selection and confirmation on the same cases can overstate a benefit. Repeated, blinded comparisons with negative controls and a noise basis can help distinguish effects; task choice still limits generalization. Ceiling scores, noisy ties, missing outcomes, or invalid runs can leave a comparison inconclusive rather than supporting deletion.

A check rejecting one known violation demonstrates sensitivity to that case, not coverage of the whole rule or absence of false positives. Rarely triggered safety and authorization controls cannot be retired merely because routine-task averages are unchanged. A predeclared, reversible, low-risk cost decision may favor less text under uncertainty; that is not proof of no effect or noninferiority.

For a candidate change, the existing [external-adoption local-gap test](04-agent/external-adoption-review.md) (§4) asks what problem is verified, what already covers it, and what the smallest useful check would be.

## Bigger goals, bounded effects

[INFERENCE] Ambitious goals and restrained permissions can coexist: a larger checkable outcome does not require an unrestricted action surface. Fresh sessions trade history for handoff and integration costs; more agents or review roles do not inherently improve accepted outcomes. PR counts and low reverts omit fix-forward defects and do not measure product value or total delivery cost.

Git branches, worktrees, and reflogs help with code-history recovery; they do not isolate credentials or undo external actions. The [external-effect recovery boundary](04-agent/runtime-trust-boundary.md) (§4a) remains the relevant contract for those effects.

A frozen failure record such as the source's `IMPOSSIBLE.md` example can support a model-upgrade replay. Changing inputs, tools, or checks at the same time answers a different question. Retained success cases are needed to examine regressions; a collection of failures alone cannot establish that an upgrade caused none.

## Evidence, portability, and retirement

The survey contains source-qualified examples, not a local demonstration of this combined design. TeaPrompt's [X4b dispositions](plans/skills-survey-corpus-rethink-2026-11-26.md#x4b-interruption-and-disposition) remain inconclusive and are not the proposed Lauren A/B/C trial. Curated-Skill and repository-context studies also test different interventions; neither settles whether all prose helps or hurts.

Model collapse from recursively generated training data, degraded use of long context at inference time, and a change of model generation are different phenomena. None alone establishes that a particular session topology or prompt will work across models. The transferable hypothesis concerns responsibilities and observable acceptance; concrete prompts, budgets, signposts, and coordination choices remain conditional on the task, model, tools, and host.

Review this reference when a linked contract changes, a source claim is corrected, or a measured regression or cost comparison contradicts its design hypotheses. A controlled comparison showing worse accepted outcomes or higher total cost would challenge a proposed context or coordination choice. A demonstrated bypass or false rejection would challenge its enforcement design. Publication and link checks establish document integrity, not behavioral efficacy.

The [artifact-promotion lens](04-agent/artifact-promotion.md) distinguishes a useful source document from a stable workflow Skill; [workflow acquisition](04-agent/workflow-acquisition.md) defines the separate replay and runtime-proof questions. This reference changes neither contract and adopts no implementation, model experiment, or automatic deletion policy.
