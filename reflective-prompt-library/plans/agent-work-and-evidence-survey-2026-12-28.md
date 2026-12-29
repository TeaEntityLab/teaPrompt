# What did the improvement cost? Eleven posts and a look at PAOS (2026-12-28)

> **Status:** Two optional Test Designer examples adopted: [protect a similar request](../02-engineering/test-designer.md#did-the-fix-break-a-similar-request) and [restore each original copy](../02-engineering/test-designer.md#did-each-copy-return-to-its-original-path). No change to Skills, routing, installation or runtime.

A translation score can improve while a second language becomes unusable. A restore can put every directory back while giving two of them the same contents. In both cases, the test needs to say what must survive the change.

## Evidence Actually Checked

The eleven X posts were read via [FxTwitter](https://api.fxtwitter.com/togethercompute/status/2126025460416921661) (checked 2026-12-28). The native pages required sign-in. Author handles and status IDs matched the supplied links. The links below identify the original posts; the mirror is not independent corroboration. The code and test assertions were read at the revisions cited below. Neither project was installed or run.

### Which translation model would we keep?

[Together AI](https://x.com/togethercompute/status/2126025460416921661) (checked 2026-12-28) trained Qwen3.8-27B to translate English into Lao. Its base model often answered in Thai instead. The authors measured both languages. Their final chrF++ scores measure overlap with reference translations, not the percentage of correct answers.

| Student training data | Lao (1,012 sentences) | Thai (300 sentences) |
| --- | ---: | ---: |
| None | 5.5 | 46.7 |
| 945 human Lao translations | 44.7 | 5.3 |
| 965 Lao translations from Kimi-K3.1-Pro | 41.8 | 44.3 |
| The same 965 plus 989 Thai translations | 41.9 | 47.4 |
| 3,834 Lao and 989 Thai translations | 44.3 | 47.8 |

Lao alone would select the human-reference run. By the end of that run, the authors report that none of the Thai test answers used Thai script. The other Lao-only run lost much less Thai. The runs also differed in training data and steps, so the table does not isolate the effect of adding Thai examples.

The [recipe](https://github.com/togethercomputer/post-training-cookbook/blob/9218b5301152c6cb31561edcef6395e2e415c7c1/recipes/distillation/lao_from_kimi_k31_pro.py#L16-L88) and [trainer](https://github.com/togethercomputer/post-training-cookbook/blob/9218b5301152c6cb31561edcef6395e2e415c7c1/post_training_cookbook/distillation/train.py#L194-L252) at `9218b530` (checked 2026-12-28) train without a generator and require a separate deployment to evaluate the trained adapter. The article describes one generator sampling during training. The intermediate checks also used part of the final Lao test set. The published scores are neither an independent replication nor confirmation on wholly unseen cases.

TeaPrompt has a related, but different, example. In [ROUTE-005](QUALITY_GATES_SUMMARY.md#paired-language-results), correct routes rose from 6/36 to 7/36, yet a different miss lost its warning. Silent downgrades rose from 13 to 14. Neither version got both languages right on any of the 18 pairs. These were synthetic requests to a deterministic router, not measurements of a host loading Skills. The [worked example](../02-engineering/test-designer.md#did-the-fix-break-a-similar-request) uses invented requests with **different** intents, not the bilingual holdout or new tuning data.

### What does PAOS restore?

[Kobin's post](https://x.com/KobinFlow/status/2126269790088052769) separates local state, the agent that does the work and an optional messaging gateway. At the time of inspection, [minimal-personal-agent-os](https://github.com/kobingogo/minimal-personal-agent-os/tree/74a06dea8c6bd3251f64f44dcd224f0c3333f97c) `HEAD` and `v0.1.0` pointed to `74a06dea` (checked 2026-12-28). The post distinguishes five Skill locations, four targets for shared instructions and two clients with security settings. A listed directory is not evidence that a client loaded its contents.

The [README](https://github.com/kobingogo/minimal-personal-agent-os/blob/74a06dea8c6bd3251f64f44dcd224f0c3333f97c/README.md#L109-L112) describes lossless restoration. [Adoption](https://github.com/kobingogo/minimal-personal-agent-os/blob/74a06dea8c6bd3251f64f44dcd224f0c3333f97c/lib/paos/harnesses.py#L551-L632) backs up divergent copies. The snapshot records paths, entry types and link targets. For an original directory, [restore_links](https://github.com/kobingogo/minimal-personal-agent-os/blob/74a06dea8c6bd3251f64f44dcd224f0c3333f97c/lib/paos/harnesses.py#L694-L752) copies the **current shared version** by name, not the saved version for that particular path (checked 2026-12-28).

The [upstream test](https://github.com/kobingogo/minimal-personal-agent-os/blob/74a06dea8c6bd3251f64f44dcd224f0c3333f97c/tests/test_paos.py#L491-L529) creates two `tdd-kit` directories with identical `SKILL.md` files but different `scripts/run.py` files (checked 2026-12-28). It checks the backup count and that selected paths return as real directories. It does not compare both restored scripts with their respective originals. That leaves automatic content recovery unproven; it does not show the backup was lost. TeaPrompt's [pinned install checks](../SKILL_INSTALLATION.md#install-helpers) compare installed bytes with a named commit, a different promise from restoring separate local edits.

**Stopping is a separate decision.** With two retries, [the Stop hook](https://github.com/kobingogo/minimal-personal-agent-os/blob/74a06dea8c6bd3251f64f44dcd224f0c3333f97c/lib/paos/gate.py#L905-L977) and [its tests](https://github.com/kobingogo/minimal-personal-agent-os/blob/74a06dea8c6bd3251f64f44dcd224f0c3333f97c/tests/test_paos.py#L224-L268) distinguish two outcomes after the first two failures. If the third check passes, the hook returns `0`. If it fails, the hook records `stuck_cap`, hands back to a person and also returns `0` (checked 2026-12-28). The [host](https://code.claude.com/docs/en/hooks#stop-decision-control) can end the turn in either case. Only the first passed verification.

### What grew by 17.2 times?

Kobin cites [Towards a Science of Scaling Agent Systems, §3](https://arxiv.org/html/2512.08296v3#S3) and [Table 5](https://arxiv.org/html/2512.08296v3#S4.T5) (v3, checked 2026-12-28). In the paper's independent setup, agents send results to an aggregator, not to one another. The paper estimates extra computation from coordination failures using execution traces. Task failure is a different measure: one minus the success rate.

| Architecture | Reported success | Reported trace amplification | Task failure relative to a single agent |
| --- | ---: | ---: | ---: |
| Single agent | 46.6% | 1.0× | 1.00× |
| Independent | 37.0% | 17.2× | 1.18× |
| Centralized | 46.3% | 4.4× | 1.01× |

The last column uses the rounded aggregate scores, e.g. `(1 − 0.370) / (1 − 0.466)`. It is not a per-task causal estimate. The fitted 45% baseline is not a cutoff either: on Workbench the decentralized group scored 66.4% against 62.9% for one agent. The [team comparison](../AGENT_KNOWLEDGE_CONSTRAINTS_AND_ACCEPTANCE.md#worked-reference-comparing-agent-teams) asks whether coordination beats the same number of independent attempts at a comparable cost.

## What the other nine posts add

| Source | Useful question and evidence limit |
| --- | --- |
| [guyingjie129](https://x.com/guyingjie129/status/2123812391427436816) (checked 2026-12-28) | Which work can a local tool repeat without another model call? The diagrams also propose waiting for a handler and resuming across sessions. The [WebMCP community draft](https://webmachinelearning.github.io/webmcp/) describes tool registration, not a guarantee of durable resumption. |
| [Viking](https://x.com/vikingmute/status/2125483204828361057) quoting [JA Westenberg](https://x.com/jawestenberg/status/2124973478927642760) (checked 2026-12-28) | What would break if left alone for 90 days? Westenberg argues for choosing what to maintain. Viking's checklist is one application, not a measured schedule. |
| [Zenus Wang](https://x.com/wzenus/status/2125791556385083833) (checked 2026-12-28) | Can a check capture what users value? Fewer disliked words need not make writing clearer. Verifiable does not mean easy: the [Agents' Last Exam v1 abstract](https://arxiv.org/abs/2606.05405v1) reports under 1% average full passes on its hardest tier. |
| [Dan Koe](https://x.com/thedankoe/status/2125643815122002300) (checked 2026-12-28) | Reserving time for one project is separable from prescribing the first morning hour. A [study of 56 volunteers](https://pubmed.ncbi.nlm.nih.gov/30357501/) found morning performance differences by chronotype, not a universal advantage or an income effect. |
| [Katelyn Lesse](https://x.com/katelyn_lesse/status/2114542280535318557) (checked 2026-12-28) | Who acted, on whose authority, and who can stop the work? [Her isolation design](https://www.katelynlesse.com/blog/secure-agents-architecture-and-sandboxing) keeps credentials and monitoring outside the sandbox. Stopping a process cannot recall an action another service has already accepted (see [Runtime trust boundary](../04-agent/runtime-trust-boundary.md), §4a). |
| [msclz](https://x.com/mscIzzz/status/2127138717294883261) (checked 2026-12-28) | Can the learner still do it later? [Prose recall experiments](https://pubmed.ncbi.nlm.nih.gov/16507066/) favored retrieval over restudy after a delay. They do not establish a universal practice duration or make correction counts a measure of mastery. |
| [Hussain Ibarra](https://x.com/HussainIbarra/status/2127428280307646572) (checked 2026-12-28) | Attention can suggest demand; repeat purchases test a different claim. [Amodei](https://darioamodei.com/essay/the-adolescence-of-technology#4-player-piano) discussed possible displacement of half of **entry-level** white-collar jobs in one to five years. [METR's historical doubling](https://metr.org/blog/2025-03-19-measuring-ai-ability-to-complete-long-tasks/) concerned human task duration at 50% agent success, not general productivity. |
| [Andrew Wilkinson](https://x.com/awilkinson/status/2127434438682542350) (checked 2026-12-28) | Can users finish and exchange their work? [PhotoCraft's roadmap](https://github.com/storytold/photocraft/blob/e97b7ebce656107aac2a1593ec3eb96e54d38f41/ROADMAP.md#L19-L48) separates about 79% feature breadth from an estimated 45% readiness for real work. Neither establishes production equivalence or future software margins. |
| [Addy Osmani](https://x.com/addyosmani/status/2128026328871952420) (checked 2026-12-28) | Which ambitious trial can we check and discontinue cheaply? Dividing an estimate by 30 is a thought experiment, not a deadline. The [earlier review](agent-trust-pyramid-survey-2026-11-15.md#follow-through-pruning-prose-without-losing-navigation) already separates retrying a failure on a new model from improving the prompt or check. |

## Candidate Adoption Ledger

| ID | Candidate | Decision and evidence | Reopen when |
| --- | --- | --- | --- |
| AWE-DOC1 | Protect a previously correct request | Adopted as an example. The [dispatch boundary](../skills/reflective-dispatch/SKILL.md#route) already exists; the example shows why a higher total can conceal a regression. | Planning and implementing no longer require distinct outcomes. |
| AWE-DOC2 | Check each restored copy | Adopted as an example. A correct layout can hide a wrong script. | The recovery promise changes or the upstream version restores and checks each original separately. |
| AWE-RULE1 | Set a team-size rule or add a Skill | Not adopted. Neither the trace metric nor the posts establish a local workflow gap. | Comparable local tasks repeatedly fail under the current guidance. |
| AWE-RUN1 | Manage installations with PAOS | Not adopted. Static inspection did not test parent-link containment, cleanup ownership or concurrent writers. | A local need and isolated recovery and write-boundary tests justify reconsideration. |

## Falsifiability

A rule that matches every mention of a test plan should improve the example's total and still fail its required implementation case. A restore that swaps the scripts should fail even with both originals present. If either result is accepted, the corresponding check is too weak.
