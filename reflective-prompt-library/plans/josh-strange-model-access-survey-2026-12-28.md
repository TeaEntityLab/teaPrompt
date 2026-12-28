# Model access and attribution: Josh Strange survey (2026-12-28)

> **Status:** Research reference only. The [worked comparison](../AGENT_KNOWLEDGE_CONSTRAINTS_AND_ACCEPTANCE.md#worked-reference-comparing-agent-runs) distinguishes success for a service from success attributable to a particular model. No Skill, routing or runtime change.

[Josh Strange's *Pulling Up the Ladder, Locking Down the Future*](https://joshstrange.com/2026/12/27/pulling-up-the-ladder-locking-down-the-future/) (published 2026-12-27; checked 2026-12-28) asks who gets to use frontier capabilities and who decides. The strongest evidence is the difference between what a provider reserves for internal research and what it offers outside. The hardest question is what that difference costs a competing team.

## Evidence Actually Checked

### Which model handled a request?

[Anthropic's announcement](https://www.anthropic.com/news/expanding-safeguards-ai-research) (2026-12-18; checked 2026-12-28) distinguishes changes to what released models learn during training from blocks on individual requests. Anthropic says its internal research models do not have these particular limits. It argues that it can contain discoveries made internally more readily than those made outside.

The [Opus and Sonnet 5.6 system card, §1.5, page 14](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=14) (2026-12-21; checked 2026-12-28) describes an LLM pretraining research block for Opus 5.6. For that block, Opus 5.5 can answer instead. The card describes visible blocks and fallback in first-party products and for API developers who opt in. Other providers may differ. This is a description of the service, not evidence that a particular request switched models.

### What else can limit access?

- **Terms of use.** [Anthropic's commercial terms, D.4](https://www.anthropic.com/legal/commercial-terms) restrict using the service to build competing products. [OpenAI's usage policies](https://openai.com/policies/usage-policies/) restrict supplying training material or signals for substitutes, including later reuse of evaluation outputs. That language was already in the [November 20 version](https://openai.com/policies/usage-policies/revisions/2026-11-20/). Research and evaluation within the stated limits remain possible, subject to the applicable agreement and [express exceptions](https://openai.com/policies/services-agreement/) (checked 2026-12-28). A successful call does not settle permitted use.
- **Eligibility.** Individuals can apply for some access under [Anthropic's verification program](https://support.claude.com/en/articles/14604842-cyber-verification-program) and [OpenAI's Daybreak](https://help.openai.com/en/articles/20001258-openai-daybreak-trusted-access). [Voyager](https://openai.com/index/voyager/) selects partners by use case and sometimes runs experiments on their behalf. [Axios](https://www.axios.com/2026/12/21/scoop-openai-anthropic-deals-unreleased-models) reported negotiations, not a price that buys unrestricted access (checked 2026-12-28).
- **Browser access.** Users [reported Amazon blocks](https://github.com/anthropics/claude-code/issues/114233), shared an [apparent support acknowledgment](https://github.com/anthropics/claude-code/issues/114233#issuecomment-7489129312) of partial restoration, and [still reported a read-only shopping refusal](https://github.com/anthropics/claude-code/issues/114233#issuecomment-8119905428) on December 27 (checked 2026-12-28). The screenshot is not a public explanation of the decision.
- **Training data.** [System card §6.5.6, pages 149–150](https://assets.claude.com/7996e9381a207d0a7254bfc3aa6d8a39cb4f5fa9.pdf#page=149) says pretraining filters removed some criticism of Anthropic's positions and actions on model welfare (checked 2026-12-28). It does not measure a resulting bias in answers about the company.

## Panel Consensus

Five parallel perspectives reviewed the article: competition, access and safety, model evaluation, user control and civil liberties. All recommended qualification for different reasons. They shared an evidence packet, not five independent measurements. A sixth perspective reviewed separate test-design examples, not the article.

### Required Wording Changes

Describe the specific use, product and version affected. Distinguish an application from approval, a filtered document from a suppressed answer, and a reported refusal from its alleged cause.

### Shared Findings

[INFERENCE] A genuine safety measure can still put a smaller team at a disadvantage. The [UK competition authority's 2024 technical report](https://assets.publishing.service.gov.uk/media/661e5a4c7469198185bd3d62/AI_Foundation_Models_technical_update_report.pdf) describes restricted access to critical inputs as a risk and leaves the cost of quality substitutes open (§2.27; checked 2026-12-28). It does not establish harm from these later policies.

### Disagreements / Residual Risks

The article's [license-plate surveillance analogy](https://ij.org/article/the-ij-database-of-alpr-abuse/) illustrates how records can be repurposed. [Disclosure in response to government requests](https://cdn.openai.com/trust-and-transparency/report-2026h1-government-requests-for-user-data.pdf) and [proactive referrals for threats of violence](https://cdn.openai.com/pdf/8e938d69-0b67-4994-b9ff-683733ed587e/openai-letter-minister-solomon.pdf) are documented (checked 2026-12-28). Neither establishes that a refusal reports lawful dissent. [Downloadable weights](https://openai.com/index/introducing-gpt-oss/) can help users leave a provider, but can also run on someone else's infrastructure (checked 2026-12-28). Who holds the weights and who receives the data are separate questions.

## Candidate Adoption Ledger

| ID | Candidate | Disposition and evidence | Reopen when |
| --- | --- | --- | --- |
| JSL-DOC1 | Show how to score a fallback | Adopted as documentation only. The run comparison holds model identity fixed but needed an example where the requested and answering models differ. | A service changes its fallback policy or the example credits a model without evidence. |
| JSL-RUN1 | Add a provider-selection Skill or automatic switching | Not adopted. [Tool and data authority](../04-agent/runtime-trust-boundary.md) matter even when a service refuses. | A local task needs an approved alternative and the existing guidance proves insufficient. |

## Falsifiability

For the worked comparison, hide the answering model on a successful task. The service result should stay the same; credit for the named model should not. No live model was tested.

For the competitive claim, compare the cost and time to reach the same quality and safety milestone by permitted alternatives, including migration and teams that gave up. Timely substitution without material extra cost would weaken the claim for that group. The evidence reviewed does not establish motive or market-wide effects.
