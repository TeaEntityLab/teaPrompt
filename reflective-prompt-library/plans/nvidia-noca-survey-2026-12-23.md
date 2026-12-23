# NVIDIA NOCA survey (2026-12-23)

> **Status:** Research reference only (`NOC-DOC1`). The [worked example](../AGENT_KNOWLEDGE_CONSTRAINTS_AND_ACCEPTANCE.md#worked-reference-was-the-limit-enforced) carries the two lessons worth reusing. No Skill, routing, runtime or installation change is authorized here.

**Can code outside the model keep a computer-use agent within scope, and do the published scores show that this costs nothing?** The design is worth studying, and its authors state most of its limits plainly. The scores do not answer the second question.

NOCA runs an agent in a sandbox and has it operate a separate computer through desktop, browser and terminal services. Models plan, act and assess. Ordinary code decides what takes effect and when a task is finished.

## Evidence

- [Source at `700c2ad`](https://github.com/NVIDIA/NOCA/tree/700c2ad9887d9e0105ad0759afbccab306764f93) (`main`, 2026-12-22; checked 2026-12-23). Apache-2.0; first release 2026-12-16. The README calls it an experimental toolkit for researchers.
- [Paper, version 1](https://arxiv.org/abs/2612.29645v1) (2026-12-17; checked 2026-12-23). Main sections read; the whole text searched for how the benchmark skills were made.
- [NVIDIA's five-controls article](https://research.nvidia.com/ai-security/five-controls-help-keep-computer-use-agents-within-scope) (2026-12-18; checked 2026-12-23).
- Leaderboards for [OSWorld 2.0](https://osworld-v2.xlang.ai/), [MyPCBench](https://mypcbench.com/) and [WeaveBench](https://weavebench.github.io/) (checked 2026-12-23).

NOCA was not installed and no benchmark was rerun. Its agent unit tests passed offline (727 passed, 83 skipped), as did 138 tests of the desktop controller's core logic.

### The five controls

| Control | What was checked | Where it stops |
| --- | --- | --- |
| Credentials stay outside the sandbox | Paper §6 only; not exercised | The agent still has every permission of the account it uses on the other computer. |
| An action must match what the agent last saw | Desktop controller tests, including refusal of stale state | Desktop only. A browser click sends a session and an element number, with nothing to show that the page is unchanged. |
| An unknown outcome is checked, not repeated | NOCA's orchestrator with scripted models and a lost reply | A repeat is possible in one mode, described below. |
| Approval covers one exact call | Paper §3.2; upstream approval tests passed | Only NOCA's own agent loop. Codex, Lite and direct requests have no approvals (paper Table 8). |
| Success must cite recorded evidence | Ten hand-written claims sent to the [code check](https://github.com/NVIDIA/NOCA/blob/700c2ad9887d9e0105ad0759afbccab306764f93/agent/src/noca_agent/orchestrator.py#L48-L82) (checked 2026-12-23) | It rejected six invalid claims, such as a missing or invented citation. It accepted an irrelevant citation, one recording a failed export and one the agent had produced with `echo`. Relevance is left to the assessor model, as the paper says. |

**When an unknown outcome is repeated.** The service received a command, then its reply was lost. With a person available, the run stopped and asked. With nobody available and tools approved in advance, a new plan that proposed the same command was allowed, and the service received it twice. [NOCA's own test](https://github.com/NVIDIA/NOCA/blob/700c2ad9887d9e0105ad0759afbccab306764f93/agent/tests/test_unattended_recovery.py#L71-L80) (checked 2026-12-23) also expects two dispatches. The planner is told not to repeat a lost action, but no code stops it. Without advance approval, the unattended run stopped before sending anything. Only a program that embeds the orchestrator can run it unattended; the command line cannot.

### Two lessons that carry over

- **A limit on one route is not a limit on the effect** (paper §6.8). The sandbox can reach only approved addresses, but NOCA sets no such limit on the other computer. Data can still leave through its browser, a command or the clipboard.
- **"Nothing went wrong" does not show that a control works** (paper §7). The agent may never have tried. The authors propose recording whether an action was attempted, blocked, detected and achieved, next to the legitimate work completed. They have published no results from this method yet.

### What the scores support

NVIDIA's article introduces the scores with "A secure agent should not come at the cost of performance." The paper says that the overhead of the checks was not measured, that no component was isolated, and that resistance to injected instructions is not reported (§6.1, §11).

**OSWorld 2.1: 83.0% partial credit, 44.4% full completion.** The leaderboard confirms first place by partial credit, as a self-reported single run. By full completion, the benchmark's primary metric, NOCA with Opus 5.5 ties Darwinx with Opus 4.8 at 44.44%. Opus 5 alone scores 44.33%. There is no entry for Opus 5.5 alone, so the table cannot separate the harness from the model.

**The skills came from the same tasks.** The run used 17 skills. The commit that [added them](https://github.com/NVIDIA/NOCA/commit/d8af565) says they were written from failed OSWorld 2.1 runs as general know-how, with no task values and nothing about grading. [Five were revised](https://github.com/NVIDIA/NOCA/commit/b0b5351) after a review of OSWorld 2.1 runs, and the [full set was started again](https://github.com/NVIDIA/NOCA/commit/c15bb5c) about three minutes later (checked 2026-12-23). The paper lists "17 skills" without saying where they came from. "One attempt per task" describes the reported run, not the first use of these tasks.

**A comparison without skills exists but is not reported.** A [run with them switched off](https://github.com/NVIDIA/NOCA/actions/runs/44991036397) finished on 2026-11-23 (checked 2026-12-23). The paper does not mention it, and the public page shows no scores.

**MyPCBench.** The paper says that same-model pairs differ mainly in the harness. NOCA was allowed 300 steps, the GPT-5.6-sol entry 100, and the self-reported Opus 4.8 entry 200 without a terminal. The paper gives NOCA's limit but not theirs.

**WeaveBench.** NOCA's 42.1% is 48 of 114 tasks. The next same-model entry, at 41.2%, corresponds to 47.

**The public build is not the one that was scored.** `main` includes none of the 17 skills. [Its test notes](https://github.com/NVIDIA/NOCA/blob/700c2ad9887d9e0105ad0759afbccab306764f93/agent/tests/fixtures/skills/README.md) place the benchmark skills on a branch that is not public, and the [public benchmark workflow](https://github.com/NVIDIA/NOCA/actions/workflows/osworld-weekly.yml) shows no completed full run on `main` (checked 2026-12-23).

## Local gap test

| Idea | Already covered by |
| --- | --- |
| Models propose, code decides | [Four-Power Split](../skills/agent-governance-scaffold/SKILL.md#four-power-split) and [runtime trust boundary](../04-agent/runtime-trust-boundary.md) (§2a) |
| Stale state, exact approval, unknown outcome | [Runtime trust boundary](../04-agent/runtime-trust-boundary.md) (§4a) |
| Evidence must be relevant, not only present | [Four harness sources](harness-four-survey-2026-11-13.md#optional-worked-reference--acceptance-needs-relevant-evidence) |
| Limit the effect, not one route | [Sink inventory](../skills/reflective-risk/SKILL.md#sink-inventory-and-unattended-envelope), without a plain example |
| A refusal by the host, not just no violation | [Governance status gate](../skills/agent-governance-scaffold/SKILL.md#verification), without a plain example |
| Final scores need untouched data | [Benchmark runner](../skills/golden-benchmark-runner/SKILL.md#module-contract) |

No missing rule was found. The two rows without a plain example are what the worked example adds.

## Candidate Adoption Ledger

| ID | Candidate | Disposition | Reopen when |
| --- | --- | --- | --- |
| NOC-DOC1 | This record and one worked example | Adopted by owner direction, 2026-12-23. Documentation only. | The authors publish containment results. |
| NOC-SK1 | New or changed Skill | No change | A local task fails for want of one of these rules. |
| NOC-RUN1 | Install or depend on NOCA | Not adopted. Running agents is outside TeaPrompt's scope, and NOCA's own checklist still lists its legal review as open. | The owner starts a computer-use project. |
| NOC-BEN1 | Cite the scores as proof that the controls cost nothing | Rejected | A matched run without the controls is published. |

## Falsifiability

The repeat finding is wrong if code at this pin rejects the identical command after an unattended recovery with advance approval. The concern about the skills shrinks if the scores without them are published and match. The probes used scripted models: they show what the code permits, not how often a real model would do it. The paper does not say whether tools were approved in advance during the benchmark runs.
