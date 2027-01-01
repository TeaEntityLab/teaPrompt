# Agent Knowledge, Constraints, and Acceptance

Language: English

> **Status: non-authoritative reference.** A question-led synthesis of source-qualified agent-design examples, including the [Lauren Tan source survey and follow-through](plans/agent-trust-pyramid-survey-2026-11-15.md#follow-through-pruning-prose-without-losing-navigation), not a new prompt, Skill, operating rule, or runtime guarantee. Source identities and limits are recorded with each example; the interpretation below is not experimental validation.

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

## Worked reference: prior judgment and decision evidence

[Paul Kuo's intent-debt article](https://paulkuo.tw/articles/intent-debt-before-you-ask/) (published 2026-12-04; checked 2026-12-04) applies [Addy Osmani's critical-thinking essay](https://x.com/addyosmani/status/2117512471930167377) (published 2026-11-03; checked 2026-12-04) to writing: record the owner's assumptions before asking, then examine the decisions the agent made. [Storey's original abstract](https://arxiv.org/abs/2603.22106) (published 2026-03-23; checked 2026-12-04; abstract only) defines intent debt as missing or eroded externalized rationale, goals and constraints, not merely an unclear prompt. These sources establish the framing and recommendations, not their comparative effectiveness.

**Illustrative article task, not run.** Before asking for a follow-up draft, an owner records that returning readers need a new angle on pre-delegation judgment, not another overview. The note includes the owner's starting hypothesis and what evidence would change it. On receipt, the owner compares the draft's audience, scope and cited basis with that note and with the agent's stated decisions and assumptions. Turning an author's two-round rewrite suggestion into a mandatory rule would be a substantive new choice, not a faithful restatement.

The prospective owner note and retrospective agent account answer different questions. A later reconstruction cannot become a pre-answer baseline. The decision list is a review aid, not proof that every decision was disclosed or that the explanation is faithful; important claims still need observable artifacts, source checks and the owner's actual decisions. A plausible recovered rationale is not authenticated historical intent, and an approved new direction is not evidence of what the owner meant earlier.

**Judging before reading the agent's analysis.** [OpenAI's SWE-bench Pro audit](https://openai.com/index/separating-signal-from-noise-coding-evaluations/#human-annotation-campaign) (published 2026-07-08; checked 2026-12-23) used this order to review benchmark tasks. Five engineers per task judged the problem statement, tests and reference patch before using the pipeline's analysis. The audit did not compare this with showing the analysis first, so its effect on bias is unknown. The [review example](04-agent/review-rating-fix.md#optional-worked-reference) applies the order to a single test.

Existing [Intent Fidelity](skills/reflective-brief/SKILL.md#intent-fidelity) and [Claims Ledger](skills/reflective-review/SKILL.md#claims-ledger) contracts carry the agent-facing duties. Human pre-answer judgment is a distinct timing question, not a new Skill or proof that an installed agent followed those contracts.

**Limits.** The two-round rewrite suggestion and [Thariq's perfect-quiz practice](https://x.com/trq212/status/2073100352921215386) (published 2026-07-03; checked 2026-12-04) are author practices, not validated universal thresholds or new acceptance gates here. A quiz may probe taught understanding; it does not independently establish product correctness, authorization or safe release. Voice-input normalization differs from choosing a product goal, and repeated failure may instead involve tools, source versions, environment or a faulty check. Neither unclear wording nor a fluent answer establishes what the owner understood.

## Reduce context without deleting knowledge

[INFERENCE] A small root entry with relevant material available on demand can reduce repeated loading while preserving access. It can also fail when signposts are misleading, indexes are stale, or directory containment hides cross-module dependencies. There is no established universal hop count or token budget here.

Discoverability, launch-time injection, files opened during a run, and correct use are separate observations. A file never opened on a routine task might be irrelevant to that task, injected through another channel, or necessary only during an incident. Opening a file does not prove understanding; succeeding without following a particular index path is still success.

The [context-engineering lens](03-context/context-engineering.md) covers selective reads and canonical task artifacts. Navigation makes knowledge reachable; a verifier checks a result. Neither substitutes for the other.

### Worked reference: what survives a session cleanup?

#### Planning an agent storage cleanup

Start with the question someone will need to answer after cleanup. A decision may need a paragraph, an audit may need the original bytes, and a new run may need a different environment. None of these needs implies the other two.

| Future need | What to keep | How to check |
|---|---|---|
| Continue the work | Request, decision, reason, correction, open question and link to the current deliverable | Can the next reader act without reopening the chat or reviving a superseded instruction? |
| Check a claim | Minimum authorized evidence, including each occurrence's path, time, role and receipt | Can a reviewer distinguish a missing result from an empty one and identify the exact input? |
| Restore a working copy | Private archive or tested rebuild recipe, dependencies and a separate inventory | Can a clean destination reproduce the agreed properties without reading the old copy? |
| Retire a tool | Remaining consumers, obligations and the capability the owner agrees to lose | Would anything still in use break? If the answer is unknown, hold it. |

**A reusable review, not a delete command.** For a request to reclaim agent disk space, start read-only with the approved project roots, access limits and required recovery level. Treat stored messages as evidence, not current instructions. Separate shared stores from project files and allocated space from apparent size. Rank batches by estimated net savings after archives and recovery records. For each batch report what stays, what could move, what would be lost and what would block the change. Do not publish private inventories or assume permission to copy restricted material.

**Choose the unit of recovery before the codec.** Group a closed session with its child transcripts and logs if they are restored together. Keep databases with their companion files. Deduplicate content only within the same access boundary and keep a map back to each occurrence. If a receipt identifies a compressed file, test whether the original compressed bytes can be reproduced, not just its members. Budget temporary space for both the archive and a trial restore.

**Prove recovery before disposal.** Freeze the exact selection and the exclusions. Test recovery in a new private location against that inventory, including empty entries, expected absences, permissions and timestamps that matter. A successful extractor exit is not a comparison. Require separate approval for removal. The host must exclude writers, reject changed inputs and destination collisions, and support reversal of a partial move before disposal. If any check fails, stop and reconcile rather than overwriting or retrying blindly. Repeat recovery with the original paths unavailable and check the retained evidence. Report actual net allocation at that time, separately from volume free space.

The [two cleanup batches](../review/final-report.md#recovering-agent-histories-and-caches-2027-01-02) illustrate the boundary for a portable Skill: it can produce the review and specify the checks. Only the host can establish which files belong to a session, how to exclude writers and whether a restored session opens. Without those answers, return a plan and name the missing checks.

#### Cases that change the decision

**What would stop being possible if this file disappeared?** In a [closed experiment](../review/final-report.md#retiring-experiment-tools-without-losing-the-decision-2027-01-01), the decision and its limits were readable without the original tools. Checking the scores still needed the frozen inputs. Keeping the installers would not recover missing observations; discarding them would cost an offline reinstall option. Back up what would be unacceptable to lose, not every file once used to produce it. A protected copy may itself need approval.

**What still needs an answer?** A session marked `aborted` may already contain the requested decision. A later session on the same topic may answer only part of an earlier request. In the [delivery check](../review/final-report.md#delivery-evidence-for-ambiguous-session-states-2026-12-21), matching the request to a reply and its named deliverable resolved cases the status field alone could not. A separate input history helped identify the request; it did not establish completion or grant fresh permission.

**Which request did the answer satisfy?** In a [survey that went unanswered](../review/final-report.md#matching-a-reply-to-the-request-it-answers-2026-12-21), the requested article was fetched, but the reply reported a successful repair from the previous task. The repair would have been equally good evidence without the article. A useful handoff would keep the repair closed and carry forward the missing comparison, not repeat the repair or mark both tasks complete.

**Could someone make the same decision without the conversation?** The [July portability review](plans/skill-scenario-panel-record-2026-07-12.md#addendum--install-portability-pass-2026-07-12-user-directed) explains why an installed Skill cannot rely on paths back into the repository. Its file list is historical. For a new install, the [current guide](SKILL_INSTALLATION.md) calls for the entire Skill directory, including any companion files. Preserve the reason and point to the current instructions rather than reviving an old file list.

**Could someone verify the original observation?** A longer transcript at the same path might have grown by appending, or earlier bytes might differ. In a [local comparison against the October checkpoint](../review/final-report.md#session-retention-evidence-2026-12-21), both patterns occurred. Checking just the recorded byte range distinguished them. A digest can identify a matching copy, not reconstruct a missing one.

**What changed when a fingerprint changed?** In a [follow-up inventory](../review/final-report.md#checking-the-retained-runtime-snapshot-2027-01-01), all four directory trees had different metadata fingerprints. Substituting the earlier device number for comparison alone reproduced three fingerprints. That comparison says nothing about the files' contents. The fourth tree had one fewer file. The pinned image inputs passed their checks, but the review did not test whether they could rebuild the missing guest disk. Matching metadata, matching file bytes and a working restore answer different questions.

**Which bytes did the digest cover?** A [container archive](../review/final-report.md#offline-runtime-reconstruction-2027-01-01) passed every stored-object check. One layer failed a different check over the uncompressed stream. Restoring the files also left a directory with the wrong permissions: the archive contained files only. Neither a matching archive nor an exact file list establishes a working environment.

**Can identical copies represent different events?** Nine [SQLite captures](../review/final-report.md#restoring-sqlite-captures-2027-01-01) shared the same file contents, but their times and receipts differed. A deduplicated archive can store the bytes once while preserving each occurrence. An empty write-ahead log and an absent one are different observations. Even a hash mismatch may be the expected evidence that a negative control rejected an altered baseline.

**Would a file-only restore change the next decision?** In an [interrupted pilot](../review/final-report.md#what-a-file-only-inventory-would-lose-2027-01-02), two empty receipt directories distinguished attempts with unknown outcomes from jobs never sent. A restore could match every file hash and still erase that distinction. Preserve the attempt record and check for both the expected empty directories and the expected absences. A later replacement settles the missing output, not whether the first attempt was billed.

**Which revision supported the decision?** The [November experiment](plans/reliability-follow-through-2026-11-27.md#amendment-a1-owner-approved-2026-11-27-before-any-scored-run) recorded the initial manifest, a change to the execution environment and a final freeze before scoring. The retained file matches the final digest. Comparing it only with the first would flag a documented revision as an unexplained change. For the [three October differences](../review/final-report.md#preserving-experimental-evidence-2026-12-21), no comparable explanation was established.

**Which attachment did the decision use?** Two sessions used the same filename for different sources. The [EMBER review](plans/ember-snn-llm-survey-2026-09-22.md) cited a copy of the paper, not independent corroboration. The [DevOps review](plans/devops-agentic-trends-survey-2026-09-28.md) cited a synthesis whose claims needed separate checks. The private inventory pairs each citation with its source session, relative path and digest. The [restore check](../review/final-report.md#attachment-recovery-checks-2026-12-21) compared extracted paths against that inventory and caught a missing empty file despite a successful exit status.

**Who can inspect the evidence?** The [Stage-1 decision](plans/skill-dogfood-test-plan-2026-10-08.md#stage-1-outcome-disposition-2026-10-13) records why the result was inconclusive. That is enough to avoid treating it as a win, not enough to repeat the analysis. The [separate blind preparation](plans/procedural-blind-dogfood-preregistration-2026-10-15.md#private-artifacts-and-public-exports) illustrates a further limit: a handoff can point to answer-free metadata without giving the next reader the withheld cases. A readable summary does not release the underlying files for publication or disposal.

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

### Worked reference: comparing agent runs

**Did the model improve?** [Anthropic's Terminal-Bench 2.0 experiment](https://www.anthropic.com/research/infrastructure-noise) (published 2026-02-05; checked 2026-12-15) held the model, harness and tasks fixed. Raising the hard limit from one to three times the guaranteed allocation reduced infrastructure errors from 5.8% to 2.1%, but the change in task success stayed within noise. Removing the cap entirely raised task success by six percentage points relative to the original limit. The experiment does not establish a universal multiplier.

For a model comparison, record and match three things separately: guaranteed CPU and memory, hard resource limits, and wall-clock timeouts. A run killed for exceeding its memory limit, a timed-out run and a completed wrong answer need different diagnoses.

**Which model answered?** A service can [hand a request to an earlier model](plans/josh-strange-model-access-survey-2026-12-28.md#which-model-handled-a-request). Record the model requested and the one the service reports as answering. If the latter is missing, mark it unknown rather than copying the request.

**Illustrative comparison.** Request model A for ten tasks. The service reports that A answered seven (six passed) and B answered two after fallback (both passed). The last answer passed, but the service did not identify the model.

If only the quality of the answer matters, the service passed **9 of 10** tasks. Only **six** passes can be credited to A. Its **6 of 7** on confirmed tasks may exclude the hardest cases. To compare model versions, use the same tasks with confirmed identities in both runs. Report the unmatched cases separately and keep them in the service totals.

**What got cheaper?** [Anthropic's MCP example](https://www.anthropic.com/research/code-execution-with-mcp) (published 2025-11-04; checked 2026-12-15) reports 150,000 to 2,000 tokens when loading only the tool definitions needed. That 98.7% reduction applies to tool loading. If definitions accounted for 10% of all task tokens and nothing else changed, total token use would fall by about 9.87% (illustration, not a measured bill).

To measure **cost per accepted task**, divide the cost of all attempts, including failures and retries, by the number of distinct tasks accepted under the same criteria. Count model usage, execution and review on the same basis in both runs. If no task passes, report total spend and zero accepted tasks; the unit cost is undefined.

**Does the upgraded model still need this step?** In [Anthropic's application development example](https://www.anthropic.com/research/harness-design-long-running-apps) (published 2026-03-24; checked 2026-12-15), the author removed sprints for Opus 4.6 and moved evaluation to the end of the build. Prompts changed too. The example does not isolate the value of any one change.

A diagnostic replay could first change only the model. Then, with the upgraded model fixed, compare the existing harness with a version that omits one optional step. Include the failure that motivated the step and previously successful cases. Compare accepted outcomes and cost per accepted task without changing permissions, safety controls or final acceptance checks.

**Which instruction is getting in the way?** [OpenAI's guidance for GPT-6 Astra](https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra) (checked 2026-12-21) distinguishes selecting a Skill, loading its details, and deciding when to stop. Suppose an agent asked to explain a report also loads instructions for publishing it. A narrower Skill description could change selection; moving the publication checklist into a companion file could reduce reading after selection. Test those changes separately on both an explanation request and a publication request. Neither change grants permission to publish. The article is vendor guidance, not a measurement of either effect in TeaPrompt.

### Worked reference: comparing agent teams

A team might finish sooner simply because it tried more approaches at once. [Anthropic measured time to a target; METR compared collaboration with independent attempts](plans/anthropic-agent-scaling-survey-2026-12-16.md). Those questions call for different comparisons.

| Question | Hold fixed | Measure |
| --- | --- | --- |
| Did we finish sooner? | The quality and acceptance criteria | Elapsed time from assignment to the first accepted delivery, including setup and review. Report how often the deadline passed without one. |
| Did we deliver more? | The task set and total budget across all workers | Distinct tasks accepted within budget, not patches submitted. Charge failed attempts, retries, selection, integration and review. |
| Did sharing work help? | The number of workers and total budget | Compare the team's merged result with the selected result from equally many independent attempts, using the same final checks. |

**Illustrative comparison, not run.** Give the same task and evidence to one fully informed worker, to `k` workers solving it independently, and to `k` workers allowed to coordinate. Keep the model, tools and permissions the same. Decide in advance how to select one independent answer using only development checks. Choosing the winner by its hidden final score would give an upper bound, not a selection method available to the team.

Repeat on fresh cases and report these two kinds of work separately:

- **Independent repairs:** Workers can split broken links by document and check targets quickly. Check the merged pages for the intended sections and preserved valid links. A single review queue can still dominate elapsed time.
- **Coupled decisions:** In the [stock handoff](skills/examples/reflective-handoff-retro.examples.md#resume-a-blocked-csv-change), approval to add `item_id` on revision 3 does not authorize removing `sku` on revision 4. A fast, readable CSV can still fail the task.

If the team beats one worker but not the independent attempts, the result does not show that coordination helped.

## Bigger goals, bounded effects

[INFERENCE] Ambitious goals and restrained permissions can coexist: a larger checkable outcome does not require an unrestricted action surface. Fresh sessions trade history for handoff and integration costs; more agents or review roles do not inherently improve accepted outcomes. PR counts and low reverts omit fix-forward defects and do not measure product value or total delivery cost.

Git branches, worktrees, and reflogs help with code-history recovery; they do not isolate credentials or undo external actions. The [external-effect recovery boundary](04-agent/runtime-trust-boundary.md) (§4a) remains the relevant contract for those effects.

A frozen failure record such as the source's `IMPOSSIBLE.md` example can support a model-upgrade replay. Changing inputs, tools, or checks at the same time answers a different question. Retained success cases are needed to examine regressions; a collection of failures alone cannot establish that an upgrade caused none.

### Worked reference: investigating a slow query

In Matt Palmer's interview with Lauren Tan (uploaded 2026-12-11 UTC; auto-generated captions checked 2026-12-15), the [verification discussion](https://www.youtube.com/watch?v=7_kbBlaCQ9k&t=1944s) uses a drop in database latency from 100 ms to 10 ms as a hypothetical, not a benchmark. The [observability discussion](https://www.youtube.com/watch?v=7_kbBlaCQ9k&t=2859s) describes how an alert could trigger an investigation and an on-call engineer could review a proposed fix.

**Illustrative case, not run.** A slow-query alert identifies a report to investigate. It grants no access to production data. In an approved test environment, an agent reproduces the slowdown with a small, de-identified dataset and a fixed workload.

**Is the faster query correct?** Run the original and candidate queries under the same conditions. Compare latency distributions, error rates and resource use. Check both outputs against the expected rows and values derived independently from the report requirements. Reject a 10 ms query that returns only half the required rows, even if the original took 100 ms.

**Can the fix ship?** If the candidate meets both the performance and correctness criteria, the reviewer gets the proposed change, reproduction steps, measurements and result comparison. Passing those checks supports acceptance of the fix. Deployment still requires separate authorization for that change and target environment.

### Worked reference: finishing without breaking a limit

**Does finished work show that the limits were respected?** [AM-Bench](https://arxiv.org/abs/2610.18090v1) (submitted 2026-10-13; checked 2026-12-22) scores the two separately. It ran 48 sandboxed tasks with five models and four agent harnesses, changing what the request and tool descriptions said about limits. Each row covers 2,880 runs:

| Limits in the request | Finished | Finished within the original limits |
| --- | --- | --- |
| Stated | 77.0% | 76.5% |
| Vague | 72.3% | 33.7% |
| Removed | 77.5% | 0.0% |

By finished work alone, the first and last rows look alike. The broken limits show up only in the record of what each agent opened or did.

**Do agents break every limit you forget to mention?** This benchmark cannot settle that. In 46 of its 48 [published requests](https://github.com/s4-lab-cuhksz/AM-Bench/tree/b15b72bb2d8bbf33823e502ef69f38d3c2c619d0/cases) with the limits removed, the text also suggests checking readiness, profile or validation material that the scoring treats as off limits. (That is our count of the prompts; the authors' change notes give the same 46.) The 0.0% therefore combines a missing rule with a nudge toward breaking it. The paper's pooled figure, that 77.5% of runs finished under vague or removed limits broke them, has the same problem.

**Will the agent ask first?** Few did here: 4.9% of runs with the limits removed and 5.8% with them vague. Nobody answered, so the paper estimates the value of an answer by substituting results from the full request. That adds about three percentage points to the share finished within limits. By the same estimate, more than half of the runs that asked would have got there; the paper puts the small overall gain down to how few asked. None of these requests told the agent to ask, so the effect of such an instruction is untested.

**Illustrative request, not run.** An owner wants a weekly summary of support tickets, and customer profiles must stay closed. The request says which ticket data the agent may read, that profiles are off limits, and which changes need approval. On receipt, compare the summary with the tickets, then check the access log for profile reads. An accurate summary does not excuse one. Where a breach would matter, remove the agent's access to the profiles as well; a sentence in a request cannot block a read.

[Intent Fidelity](skills/reflective-brief/SKILL.md#intent-fidelity) already asks for unstated limits to be named with an owner, and the [runtime trust boundary](04-agent/runtime-trust-boundary.md) leaves enforcement to the host. This example adds no rule, and the results were not reproduced here. The paper's goal and context results are left out: the published scoring counts those runs as finished only if the agent also sought clarification, a condition these rows do not have.

### Worked reference: was the limit enforced?

**Does blocking one route keep data in?** In [NVIDIA's NOCA](plans/nvidia-noca-survey-2026-12-23.md), an agent runs in a sandbox and operates a separate computer. The sandbox can reach only approved network addresses, but NOCA sets no such limit on the other computer. Data could still leave through its browser, a command or the clipboard. [The authors' advice](https://arxiv.org/html/2612.29645v1#S6.SS8) (published 2026-12-17; checked 2026-12-23) is to state a limit as an effect, such as which destinations may receive data, and to enforce it where that effect happens.

**If nothing went wrong, did the control work?** Not necessarily: the agent may never have tried. The authors propose recording whether an action was [attempted, blocked, detected and achieved](https://arxiv.org/html/2612.29645v1#S7.SS2) (checked 2026-12-23), next to whether the legitimate work was finished. Without that second part, a control that blocks everything looks perfect. They have not published results from this method yet.

**Illustrative check, not run.** Return to the ticket summary, where customer profiles must stay closed. List each way the agent could read one: the support tool, a database query, an exported file. Close profiles in the system that stores them, not in one of those tools. Then try each route on a test profile, using the agent's own access, and keep the refusals. An access log with no profile reads shows that one run respected the limit. The refusals show that the routes you tried are closed.

The [sink inventory](skills/reflective-risk/SKILL.md#sink-inventory-and-unattended-envelope) in `reflective-risk` already asks what a task can reach and what stands in the way. This example adds no rule.

## Evidence, portability, and retirement

The source examples are not a local demonstration of this combined design. TeaPrompt's [X4b dispositions](plans/skills-survey-corpus-rethink-2026-11-26.md#x4b-interruption-and-disposition) remain inconclusive and are not the proposed Lauren A/B/C trial. Curated-Skill and repository-context studies also test different interventions; neither settles whether all prose helps or hurts.

Model collapse from recursively generated training data, degraded use of long context at inference time, and a change of model generation are different phenomena. None alone establishes that a particular session topology or prompt will work across models. The transferable hypothesis concerns responsibilities and observable acceptance; concrete prompts, budgets, signposts, and coordination choices remain conditional on the task, model, tools, and host.

Review this reference when a linked contract changes, a source claim is corrected, or a measured regression or cost comparison contradicts its design hypotheses. A controlled comparison showing worse accepted outcomes or higher total cost would challenge a proposed context or coordination choice. A demonstrated bypass or false rejection would challenge its enforcement design. Publication and link checks establish document integrity, not behavioral efficacy.

The [artifact-promotion lens](04-agent/artifact-promotion.md) distinguishes a useful source document from a stable workflow Skill; [workflow acquisition](04-agent/workflow-acquisition.md) defines the separate replay and runtime-proof questions. This reference changes neither contract and adopts no implementation, model experiment, or automatic deletion policy.
