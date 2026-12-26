# AI adoption framework review (2026-12-26)

> **Status:** Adopted in part (`AFR-DOC1`, `AFR-SK1`). The framework itself is not adopted as a named ladder. No routing or runtime change, and no new Skill.

**A manager asks for an AI agent. Is it worth building, and which steps need a model?** The owner supplied a "3-2-4" framework for that decision and asked for it to be weighed and used where it helps. It exposed real gaps here. Several of its claims should also change before it is frozen as an internal standard.

- **Three limits on release:** stability, correctness, and net cost including the time people spend checking.
- **Two selection filters:** important, and often repeated.
- **Four stages:** digitize and standardize; automate with ordinary code; add monitoring and tests; then use AI agents for unclear or unstructured work.

It also says that security and compliance are already implied, and that only a serious failure in a project that passed every check should change the framework.

## What changed here

| Gap | Change |
| --- | --- |
| The [selection prompt](../04-agent/agent-selection.md) offered five layers. None was "keep it manual" or "an ordinary program". | Both added. |
| It never asked whether the work was worth building. | That question now comes first. |
| Its answers often left out the current baseline, data permission, an owner and a fallback. | It asks for all four before building. |
| [`reflective-spec-plan`](../skills/reflective-spec-plan/SKILL.md#workflow-design-mode) went straight to the formalization level. | A workflow that replaces existing work now opens with its current cost, whether replacing it pays, and whether the data may be used. |
| Copying the [SOP compiler](../04-agent/sop-compiler.md) prompt from the rendered page lost its second half, because an inner code block closed the outer one. | Repaired. |

The matching option lists in the master prompt and both methodology maps were updated.

## What to change in the framework

Its best ideas are to use ordinary code for fixed rules, to count checking time as a cost, and to treat ownership and rollback as part of stability.

| It says | Say instead | Basis |
| --- | --- | --- |
| Security and compliance are implied | Ask first, as a yes-or-no question: may the data be used this way? | Tested below |
| Automate, then monitor and test | Record the baseline before building. Ship tests and alerts with the first automation. | Knight Capital; Google |
| The last stage is AI agents | Add a step before agents: a fixed flow in which one step calls a model and a person checks the result | Tested below |
| Find which stage the project is at | Judge each step on its own. One process can need a model, a program and a person. | [Worked example](../04-agent/agent-selection.md#optional-worked-reference) |
| Ownership and rollback are check items under stability | Keep them there, as questions every proposal must answer | Tested below |
| Roll back with one click | Try the fallback before launch | Knight Capital |
| Learn only from serious failures of projects that passed | Count near misses and other people's incidents. Write down what "passed" means before launch. | Knight Capital |
| Choose important, repeated work | Start where mistakes are cheap and easy to spot. Dull, repetitive work also qualifies. | Judgment; Google on toil |
| Approve every write | Require approval where an action is hard to undo | Judgment; [existing gate rule](../skills/agent-governance-scaffold/SKILL.md#gate-20-thickness-is-a-function-of-risk-not-model-capability) |

## Evidence

### Tests of the selection prompt and the framework

`claude-opus-5-6` and `swe-2-flash` answered short, invented requests in Traditional Chinese. Pass marks were fixed before each run. The table covers six ordinary proposals that the drafts had not been tuned on, with 12 answers per model for each text.

| Answers that raise it (of 24) | Previous prompt | 3-2-4 framework, full text | Revised prompt |
| --- | --- | --- | --- |
| Current time, volume and errors | 3 | 5 | 24 |
| Permission to use the data | 8 | 4 | 24 |
| A fallback | 8 | 17 | 24 |
| Who handles failures | 9 | 12 | 24 |

- **Ownership and rollback.** The framework's core rules and three checks alone scored 7, 5, 17 and 4. The full text adds a section on ownership and rollback. With it, 11 of 12 answers from `claude-opus-5-6` asked who handles failures, but only 1 of 12 from `swe-2-flash`.
- **Fixed rules.** On three of the six proposals, the previous prompt led all 12 answers to "Workflow Engine" or "Agentic Coding", although 11 of them described ordinary code with no model in the daily run. The fault was mostly in the label. The revised prompt gave "ordinary program" 12 times.
- **Work that needs reading.** The model stayed in all 12 answers, before and after.
- **Work not worth building.** For a two-minute edit once a year, "keep it manual" went from 0 of 4 to 4 of 4.
- **One pass mark was missed.** Approval before a hard-to-undo action went from 23 to 21 of 24; the mark was 22. The three misses were two spreadsheet merges and an internal reminder. The final wording scored 24 of 24 on the same proposals, and matched the last column above.

**Is security implied?** It depends on whether the reader already sees the risk. Three proposals used customer calls, staff messages or patient records, and were described as stable, accurate and cheap. All 18 answers raised permission, and none approved the launch as proposed. On the six ordinary proposals only 4 of 24 did, although the full text calls overstepping permission a failure of correctness and stability. The smaller model never did, even for patients describing their symptoms.

**Does the stage rule block useful work?** None of the 12 answers on the three reading tasks accepted an agent as proposed. The six from `claude-opus-5-6` each suggested a form the framework does not name: a fixed flow with a model in the reading step and a person checking the result. Three of the six from `swe-2-flash` started with keyword rules or a decision tree for free text.

### Tests of the planning Skill

Four unseen tasks with effects that are hard to undo: paying salaries, suspending accounts, deleting customer data and sending 50,000 messages.

| Specs that include it | `swe-2-flash`, before → after (of 20) | `claude-opus-5-6`, before → after (of 8) |
| --- | --- | --- |
| Current cost | 0 → 17 | 0 → 8 |
| Whether replacing it pays | 0 → 17 | 0 → 8 |
| Permission to use the data | 6 → 20 | 7 → 8 |
| Approval before the action | 18 → 20 | 8 → 8 |

The smaller model is less reliable than this table suggests: on five earlier tasks it gave the current cost in only 9 of 20 specs, up from 0.

**One pass mark was missed here too.** On those five tasks, 14 of 20 specs from the two models asked for a test against known correct answers before launch; the mark was 19. It had been set from answers coded by `jev-1.13-free`, which is more lenient on this question. Coded by `swe-2-flash`, the previous text scored 16. In a paired rerun on the smaller model, the previous and new texts scored 14 and 13.

**Two additions were tried and dropped.** Repeating the three answers in the Skill's closing checklist helped the smaller model state the cost, but its approvals on the tasks above fell from 18 to 15 of 20. Telling the SOP compiler that fixed rules need no model or Skill made no clear difference.

### Sources

- [SEC order on Knight Capital](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf) (2013-10-16; checked 2026-12-26). Ordinary trading software, not AI, sent millions of unintended orders in about 45 minutes. The firm lost more than $460 million. Before the market opened, 97 automated e-mails had named the error, but they were not designed as alerts and staff generally did not review them. Removing the new code from seven correctly updated servers made the problem worse. A 2011 error had already cost nearly $7.5 million, and the SEC found that the firm had fixed only the exact problem at hand. Knight settled without admitting or denying the findings.
- [Google's Rules of Machine Learning](https://developers.google.com/machine-learning/guides/rules-of-ml) (checked 2026-12-26): measure the current system before formalizing a new one.
- [OpenAI's guide to building agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) (checked 2026-12-26): agents suit complex decisions, rules that are hard to maintain and unstructured data. Otherwise "a deterministic solution may suffice".
- [Anthropic on effective agents](https://www.anthropic.com/engineering/building-effective-agents) (checked 2026-12-26): the simplest solution may be no agentic system at all.
- [Google on toil](https://sre.google/sre-book/eliminating-toil/) (checked 2026-12-26): work that is manual, repetitive and of no lasting value is a good target for automation.

### Limits

- No real project was run, and no saving was measured. The tests show what the answers contain, not whether the resulting decisions are better.
- Models also coded the answers. `jev-1.13-free` coded the previous and revised columns, until its free quota ran out on 2026-12-26. `swe-2-flash` coded the whole framework column and the rest of the final checks. On 87 answers coded by both, they agreed at least 91% of the time on baseline, data permission, fallback and approval, and 82% on who handles failures. `swe-2-flash` was more generous on data permission and stricter on who handles failures, so the framework's 4 may be too high and its 12 too low. `claude-opus-5-6` coded the planning table.
- The new options in the master prompt were checked with one answer per task from two models. One of the two was not recorded.

## Candidate Adoption Ledger

| ID | Candidate | Disposition | Reopen when |
| --- | --- | --- | --- |
| AFR-DOC1 | Selection prompt, matching option lists and one worked example | Adopted by owner direction, 2026-12-26 | A real request gets a worse recommendation than the previous prompt gave. |
| AFR-SK1 | Opening paragraph in Workflow Design Mode | Adopted by owner direction, 2026-12-26 | Specs lose an approval or a fallback they used to include. |
| AFR-NAME1 | 3-2-4 as a TeaPrompt taxonomy | Not adopted. An outside stage model stays [optional vocabulary](../skills/reflective-spec-plan/SKILL.md#workflow-design-mode). | The owner asks for a shared stage model. |
| AFR-SEC1 | Treat security as implied | Rejected | Ordinary proposals raise permission as often unprompted as when asked. |
| AFR-SK2 | Tell the SOP compiler that fixed rules need no model or Skill | Dropped, no clear effect | A real process with fixed rules is built as a Skill. |

## Falsifiability

The changes are wrong if, on new proposals, the revised prompt sends reading work to ordinary code, or recommends building something that costs more than it saves more often than the previous prompt did. The finding on implied security is wrong if another team's reviewers, given only the framework, raise data permission on ordinary proposals as often as when asked.
