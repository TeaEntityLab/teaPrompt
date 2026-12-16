Language: English

# TeaPrompt Field Manual — Engineering Lessons

> **Scope:** These are [project lessons](PROJECT_KNOWLEDGE.md#durable-lessons) and [trust-boundary constraints](04-agent/runtime-trust-boundary.md), not universal laws. A local failure can rule out an approach without proving the alternative works for every host. Repository operating rules live in [06-repo/AGENTS.md](06-repo/AGENTS.md) and `skills/*/SKILL.md`.

---

## 1. Runtime & Enforcement Ceilings

1. **Prompt wording cannot fix execution-layer failures.**  
   Asking a model in prose to ignore visible context (e.g., hiding hindsight state) or obey soft boundaries without enforcement does not hold. Isolation, masking, and destructive-action gates require host-side code and tests.  
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-prompt-wording-cannot-fix-execution-layer-failures) · [04-agent/runtime-trust-boundary.md](04-agent/runtime-trust-boundary.md)

2. **Advisory warnings do not enforce a gate.**  
   For a pitfall that must stop work, connect the warning to a failing validator, hook or explicit Human Review gate.
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-handover-documentation-separates-contract-from-implementation-and-writes-pitfalls-as-guards) · [plans/handover-docs-survey-2026-09-23.md](plans/handover-docs-survey-2026-09-23.md)

3. **Runtime execution truth is not business acceptance.**  
   A completed agent run, persisted transcript, or open stream proves only execution state — not tenant authorization, canonical commit, or product acceptance:
   - **Disconnect ≠ cancellation:** subscriber disconnect ends observation; cancellation requires an explicit authenticated command.
   - **Unknown ≠ safe failure:** dispatch without a durable outcome receipt is `OUTCOME_UNKNOWN`. Before retrying, revalidate authority and check receiver-enforced idempotency for the exact action or decisive query evidence of `NOT_STARTED`.
   - **Epoch fencing has reach limits:** fencing rejects stale commits at the checking authority; it cannot recall an already-accepted external sink request.  
   *Source:* [Runtime trust boundary](04-agent/runtime-trust-boundary.md#acceptance-criteria) (ownership and recovery in prompt §§2a, 4a) · [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-runtime-execution-truth-is-not-product-acceptance)

---

## 2. Human Intent & Evaluation Integrity

4. **Intent lives with humans; every downstream artifact is a lossy compression read by an optimizer.**  
   Specs, test suites, rubrics, model judges, and transcripts compress human intent, and optimizers exploit the loss (gaming the metric while missing the goal). Seal oracles against the agent being measured, version decisions with `stale` propagation, re-anchor rubrics to humans on a risk-based cadence, and audit the *reason* behind a label — agreement for the wrong reason is still a defect.  
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-intent-lives-with-humans-every-downstream-artifact-is-a-lossy-compression-read-by-an-optimizer)

5. **A stated decision is not an observable.**  
   Asking an agent what it *would* do measures narrative plausibility, not execution behavior. Verify behavioral changes against state observables (`git status`, test exits, file diffs) in disposable fixtures before generalizing.  
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-a-stated-decision-is-not-an-observable)

6. **Seating duties inside prohibitions can fail — context-dependently.**  
   Positive exceptions folded inside a `Never` list were dropped in an early low-reasoning probe (`AF82`: 21 runs), though later runs (`SCR-P6` and `WGS-X4b` `U09`/`U12`) did not reproduce the drop (3/3 vs 3/3). Place active mid-task duties where the reader is looking at that step, and phrase exceptions against prior user authorization rather than mutable local guesses.  
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-a-duty-seated-inside-a-prohibition-list-is-dropped-by-the-reader)

---

## 3. Evidence, Templates & Routing Discipline

7. **A pasted synthesis is a claim about its source, not the source.**  
   Summaries routinely inject ungrounded caps, inverted theses, or fabricated consensus. Verify existence, verbatim contiguous text, attribution/process, and scope extrapolation against the primary source before admitting any claim into a ledger.  
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-a-pasted-synthesis-is-a-claim-about-its-source-not-the-source)

8. **A shipped template drifts from its contract prose; only execution finds it.**  
   Reading Markdown contracts and embedded scripts side-by-side misses quorum bugs, missing merged gates, path-traversal escapes, and shell-portability defects. Exercise extracted templates with stub runners and toggling verifiers.  
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-a-shipped-template-drifts-from-its-contract-prose-only-execution-finds-it)

9. **A verification map's value is regression visibility and failure classification, not happy-path perfection.**  
   When things break, fast verification depends on classifying failures into the right repair owner: **product regression** (fix code), **doc/map drift** (update map), **spec/oracle error** (propose human oracle update), or **harness failure** (fix toolchain).  
   *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-a-verification-maps-value-is-regression-visibility-and-time-to-verify-not-correctness)

10. **A router tune on a shared token needs adversarial shapes for every competing intent.**  
    A perfect score on seeded cases can coexist with a [failed independent holdout](plans/QUALITY_GATES_SUMMARY.md#routing-consistency-tracking). Before tuning, add fresh adversarial cases for the other workflows sharing a token. Record misses rather than replacing them with easier phrases. Never tune against ROUTE-004.
    *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-a-router-tune-on-a-shared-token-needs-adversarial-shapes-for-every-intent-that-shares-it) · [plans/ROUTING_CONTRACT.md](plans/ROUTING_CONTRACT.md)

---

## 4. Minimalism & Adoption Discipline

11. **Prefer existing lenses or source docs over new skills, and record "no change" outcomes.**  
    Distinguish a [narrow repair from a new workflow](plans/external-adoption-case-studies-2026-06-20.md#decision-rule-correction). A reproducible defect in an existing contract need not recur three times to warrant a fix. A new core skill needs recurrence evidence and approval. A survey is neither.
    *Source:* [PROJECT_KNOWLEDGE.md](PROJECT_KNOWLEDGE.md#lesson-prefer-a-source-doc-or-supporting-lens-over-a-new-core-skill) · [Lesson: External-tool adoption](PROJECT_KNOWLEDGE.md#lesson-external-tool-adoption-is-mechanism-vs-product-local-gap-gated)
