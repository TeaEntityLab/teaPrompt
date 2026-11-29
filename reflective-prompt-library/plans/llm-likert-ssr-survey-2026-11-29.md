# Likert Readouts and Synthetic Survey Validity (2026-11-29)

> **Status:** `SSR-DOC1`, research reference only. No change to Skills, review templates, routing, acceptance criteria, or runtime. The owner requested a commit of the completed source survey; this record does not grant an experiment or adoption.

## Research Question

[Wisely Chen's SSR article](https://ai-coding.wiselychen.com/llm-likert-rating-elicitation-ssr/) (2026-11-24; checked 2026-11-29) argues for reading distributions rather than single ratings. Which claims survive the controls, and what can they tell a TeaPrompt reviewer?

**Decision:** Keep the distinction between matching a distribution, ranking alternatives, and judging individual cases. Do not adopt semantic similarity rating (SSR), prohibit direct scores, or turn a model probability into an acceptance gate.

## Evidence vs Inference

### What SSR measured

[Maier et al., arXiv v3](https://arxiv.org/html/2510.08338v3#A5.T1) (2025-10-27; checked 2026-11-29) report 57 U.S. personal-care concepts and 9,300 human respondents. The outcome was stated purchase intent, not buying. SSR maps a free-text response to five anchor statements using cosine similarity. It subtracts the lowest similarity in each set, normalizes, then averages across six sets. The study did not validate these normalized similarity weights as probabilities of individual answers.

For image stimuli, full demographic profiles, and generation temperature 0.5, the paper reports the following (Appendix E, Table 1). Correlation attainment is the Pearson correlation between synthetic and human **concept means**, divided by the human split-half reference; the raw SSR correlations are 0.724 and 0.720. KS similarity is one minus the largest difference between the two cumulative rating distributions, averaged across concepts. The human split-half reference is an empirical comparator, not a mathematical upper bound.

| Readout | GPT-4o: attainment / KS similarity | Gemini 2.0 Flash: attainment / KS similarity |
| --- | ---: | ---: |
| Direct integer | 81.7% / 0.26 | 80.2% / 0.39 |
| Free text, then a separate model call to assign an integer (FLR) | 84.7% / 0.72 | 92.1% / 0.59 |
| SSR, six anchor sets averaged | 90.2% / 0.88 | 90.6% / 0.80 |

- **A closer distribution can conceal a worse ranking.** Without demographic profiles, Gemini's image-stimulus SSR attained KS similarity 0.91 but only 15.5% correlation attainment over the same six sets. The 50.1% figure is the best single set, not the average. With profiles, FLR still had a higher attainment than SSR for Gemini in the matched rows above.
- **Zero-shot elicitation is not a held-out evaluation of the whole scoring pipeline.** The anchors were manually optimized for these 57 surveys (§5). The LightGBM comparison used splits by concept but gave LightGBM only demographic and coarse concept attributes, while the LLM also saw the concept stimulus (Appendix D). Neither comparison establishes performance on a new market or use.

### What the four follow-up studies tested

| Primary source | Reported result and limit |
| --- | --- |
| [Item-Mean Surrogates, v2](https://arxiv.org/html/2608.29455v2#S2) (checked 2026-11-29) | Across four public datasets, predicting the item mean from other participants beat the tested LLMs on individual-answer accuracy. In the repeated-item analysis, the LLM recovered about one tenth of stable person-by-item variation; participants' earlier answers to the same items recovered 58%. The first figure is a share of stable variation, not individual-answer accuracy or proof that individual preference is unlearnable. |
| [Can AI Agents Simulate A/B Test Outcomes?, v3](https://arxiv.org/html/2608.02345v3#S3.T3) (checked 2026-11-29) | On 67 historical marketing tests of click-through rate, uncalibrated sign overlap was 0.70, below 0.75 from always reporting a 0.5 probability of positive effect. Sign accuracy was also 0.70 but is a different metric. The body does not claim clear directional signal. The roughly 77-fold reduction was in noise-corrected mean squared error on **16** tests, fitting each calibration in the pre-period and applying it to the treatment period (§4.2). Pairing both arms on each synthetic profile reduced average standard error to roughly 1/2.4 of the unpaired value (§4.3); magnitude bias remained. |
| [Scored vs. Generated Readouts, v1](https://arxiv.org/html/2609.09882v1#S4.T1) (checked 2026-11-29) | In 10 of the 11 comparable open-weight AUC rows, scoring answer tokens ranked binary retail outcomes better without a generated rationale. The headline 12/13 also counts an API number-first comparison with no logprobs and a delisting comparison with a single-class generated arm. Some rationale-first runs ranked worse but calibrated better. The conditions share checkpoints and datasets; they are not independent replications. |
| [Probable but Not Valid, v1](https://arxiv.org/html/2610.14912v1#S5) (checked 2026-11-29) | In one Lithuanian organizational survey (263 people, 68 items; 100 profiles evaluated), averaging returned probability vectors matched item marginals better than rounding them. All 14 decision models lost to other respondents' item frequencies as forecasts of individual answers under the ranked probability score. The marginal result does not establish fidelity of item correlations, factor structure, or individual predictions. |

These are related studies, not independent reruns of the SSR experiment. The article's claims about reliable A/B screening and the general superiority of extracting probabilities are stronger than the comparisons establish.

### Released code and limits

The package's [v1.1.0 release](https://github.com/pymc-labs/semantic-similarity-rating/releases/tag/v1.1.0) (checked 2026-11-29) resolves to `86dcd2597c7824e4fd6546b884c5500c43a4b022`. The release vectorizes temperature scaling and regularization and exposes cached similarity statistics for parameter sweeps. The pinned [`ResponseRater`](https://github.com/pymc-labs/semantic-similarity-rating/blob/86dcd2597c7824e4fd6546b884c5500c43a4b022/semantic_similarity_rating/response_rater.py) defaults to `all-MiniLM-L6-v2` in text mode and accepts precomputed vectors; the study used `text-embedding-3-small`.

The pinned [LICENSE](https://github.com/pymc-labs/semantic-similarity-rating/blob/86dcd2597c7824e4fd6546b884c5500c43a4b022/LICENSE), [README](https://github.com/pymc-labs/semantic-similarity-rating/blob/86dcd2597c7824e4fd6546b884c5500c43a4b022/README.md), and [package metadata](https://github.com/pymc-labs/semantic-similarity-rating/blob/86dcd2597c7824e4fd6546b884c5500c43a4b022/pyproject.toml) disagree (checked 2026-11-29): the license file is Apache-2.0; the other two say MIT. Clarify before reuse. [INFERENCE] Equal similarities at the default epsilon of zero leave the normalization denominator at zero in the source; the edge was not tested here. No package, model, or primary experiment was run, and raw commercial survey records were not obtained.

## Candidate Adoption Ledger

| ID | Candidate | Disposition | Reopen when |
| --- | --- | --- | --- |
| SSR-DOC1 | This dated record and catalogue entry | Reference only. Preserve the source-qualified counterexamples without changing the review workflow. | A source correction, a new release that resolves the license conflict, or a replication with mapping chosen before evaluation. |
| SSR-SK1 | Require SSR, token probabilities, or a probability threshold for reviews | Not adopted. [Review evidence tiers](../skills/reflective-review/SKILL.md#evidence-tiers) already separate model judgment, its reason, and independent acceptance. [Golden Benchmark Runner](../skills/golden-benchmark-runner/SKILL.md#methods) already separates selection from final evidence and records judge and rubric identity. No local consumer defect was demonstrated. | A named review process needs ordinal or probabilistic outputs and shows repeatable errors not caught by the existing case-level checks. |

## Falsifiability and Handoff

**Illustrative control, not an observed TeaPrompt failure:** Two of four artifacts independently meet acceptance. A judge that accepts precisely the other two has the right pass rate and gets every case wrong. If a host evaluates a new readout, compare it with the current rubric and a simple baseline on the same separately labeled, untouched cases. Measure false passes and false rejects per case before evaluating ranking or probability calibration. Freeze the labels, anchors, model and threshold before the final comparison. If aggregate scores improve while false passes rise, the new readout is not a better acceptance check. A separately approved trial, not this record, would establish local utility.
