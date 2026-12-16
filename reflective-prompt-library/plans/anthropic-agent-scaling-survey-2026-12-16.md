# Evidence from scaling agents at Anthropic (2026-12-16)

> **Status:** Research reference only (`EFS-DOC1`). The [worked comparison](../AGENT_KNOWLEDGE_CONSTRAINTS_AND_ACCEPTANCE.md#worked-reference-comparing-agent-teams) separates the benefit of more attempts from the benefit of collaboration. No default team size, Skill, routing change or experiment is authorized here.

**Does a larger team reach a target sooner, and is communication the reason?** Anthropic measured the first question. METR tested the second on different tasks. Neither establishes an optimal team size for TeaPrompt.

## Evidence vs inference

[The Anthropic Institute article](https://www.anthropic.com/institute/scaling-agents) and [technical report](https://assets.claude.com/0cc541ea7ca88ae952caee54060fba473d45947d.pdf) (published 2026-12-15; checked 2026-12-16) are the same study. Zhengdong Wang wrote it with research direction from Marina Favaro and Jack Clark. The figures below are reported results, not an independent analysis of internal logs.

### What grew at Anthropic

By October 2026, about 43,000 agents ran concurrently on Anthropic's most-used internal platform. From March to October, the share working in teams of at least ten rose from 1% to 72%. A team here means agents working on the same project at the same time, not necessarily exchanging results (Figures 2–3).

For about 20,000 sampled sessions per month, Claude Sonnet 5.5 estimated how long the work would take a person. Work estimated at a week or more rose from 4% to about 70% of **output tokens**. Open-ended tasks rose from 5% to 41% **among sessions with human participation that Claude judged successful**. That is not the success rate on open-ended tasks. October's estimated work volume was 195 times March's, not a measured productivity gain: models, software, task mix and staffing changed, and the estimate omits waiting for experiments and decisions (Figures 6–8).

Coordination itself generates work. One team made 61,435 permission requests to another agent in a day and added 11 agents to handle paperwork. That is one incident, not a typical rate. Across the platform, about a third of October's output tokens went to checking work. The amount of checking does not say how many defects it caught.

### Two different 95% targets

In 14 internal tests with Claude Fable 5.2, teams of 10, 30 and 100 agents ran for 180, 60 and 18 hours respectively. Each allocation was 1,800 agent-hours, not a matched bill or token allowance.

- **Figure 10, per task:** The target was 95% of the **10-agent team's score after 18 hours**, not after its full 180 hours. Fitting time to target as `T(N) = W / N^λ` gave team scaling factors from 0.38 to 0.91. At `λ = 0.5`, four times as many agents would halve the time. A common setup period that extra agents cannot shorten is a proposed explanation for slower early gains, not an established constant (footnotes 1–2).
- **Figure 11, average progress across tasks:** Each task's reference was the **100-agent team's final score**. At 50% of that reference, the larger team was about 4 times as fast as the 10-agent team and used 2.5 times the output tokens. At 95%, it was about 10 times as fast and used 1.14 times the output tokens. These ratios describe the average curves, not every task. Output tokens exclude input, tools and human review; a relative score is not a product acceptance threshold.

Other limits matter. In one training-step test, one Opus 5.5 agent achieved a 1.9× speedup of the training step versus 1.4× for four Opus 5 agents (Figure 12 discussion). With one microscope, increasing the team from eight to 32 yielded only about 20% more observations. At 16 agents, adding a second microscope yielded about two-thirds more (Figure 14). In an open-ended project, the count was results posted per question, not independently confirmed discoveries (Figure 15).

### What collaboration added

[METR's swarm experiments](https://metr.org/blog/2026-11-20-q4-2026-capability-update/#swarm-experiments) (published 2026-11-20; checked 2026-12-16, Figures 60–67) compared agents sharing a forum with the best score from the same number of independent attempts at matched total token spend. The clearest consistent benefit was on nanoGPT, where feedback was quick and work could build on earlier gains. On Minecraft Bot and Train a Program, teams often did worse: feedback was slow and agents could share a misleading practice metric while the real score stayed hidden. Team sizes and repetitions varied unevenly. This is a different comparison, not a replication of Anthropic's speedups.

## Falsifiability

[INFERENCE] Communication may help when independent contributions can be checked quickly and combined. A shared bottleneck or a misleading check can reverse that advantage. If a team beats one worker but not equally many independent attempts after selection and integration costs, the result does not establish a collaboration benefit. TeaPrompt's [task comparison](QUALITY_GATES_SUMMARY.md#task-outcomes) varied guidance, not team size. Local benefit remains unknown.

## Candidate Adoption Ledger

| ID | Candidate | Disposition | Reopen when |
| --- | --- | --- | --- |
| EFS-DOC1 | Source record and worked comparison | Documentation only. The [existing review example](../04-agent/review-rating-fix.md) already compares split and fully informed review under the same budget. | A source correction changes a comparison, or repeated matched local trials establish where collaboration helps or hurts. |
