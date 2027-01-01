# golden-benchmark-runner — Examples

Companion examples for the domain-pack skill. These show expected ledger,
delta-table, and verdict shapes with confound labeling — not proof that a
skill effect was measured.

## Example 1 — Service scores vs confirmed model scores

Input:

```text
Compare four container tasks with AGENT_CMD="run-agent --model model-a --prompt-file {prompt_file}". Approved caps: 8 invocations, 120s each, $10 total. Each arm has 1 CPU and 512 MiB guaranteed, with hard limits of 2 CPUs and 1024 MiB.
```

Illustrative service receipts: B002/T exhausted its time cap without reporting
a model. B004/T fell back to `model-b`. B006/T succeeded without reporting a
model. All other receipts confirm `model-a`. Agent identity is not evidence
of which model answered.

Expected output shape (all required ledger fields; hashes and UTC times abbreviated):

```jsonl
{"task_id":"B001","arm":"C","requested_model":"model-a","answering_model":"model-a","agent":"runner","agent_version":"1","candidate_sha256":"<c1>","score":0,"completion":"completed","status_reason":"scorer-verdict","scorer_executable":"fixtures/B001/oracle.py","scorer_revision":"<s1>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"control-first","observed_at":"<t1>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
{"task_id":"B001","arm":"T","requested_model":"model-a","answering_model":"model-a","agent":"runner","agent_version":"1","candidate_sha256":"<treatment1>","score":100,"completion":"completed","status_reason":"scorer-verdict","scorer_executable":"fixtures/B001/oracle.py","scorer_revision":"<s1>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"control-first","observed_at":"<t2>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
{"task_id":"B002","arm":"T","requested_model":"model-a","answering_model":"unknown","agent":"runner","agent_version":"1","candidate_sha256":null,"score":null,"completion":"censored","status_reason":"cap-exhausted","scorer_executable":"fixtures/B002/oracle.py","scorer_revision":"<s2>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"treatment-first","observed_at":"<t3>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
{"task_id":"B002","arm":"C","requested_model":"model-a","answering_model":"model-a","agent":"runner","agent_version":"1","candidate_sha256":"<c2>","score":100,"completion":"completed","status_reason":"scorer-verdict","scorer_executable":"fixtures/B002/oracle.py","scorer_revision":"<s2>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"treatment-first","observed_at":"<t4>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
{"task_id":"B004","arm":"C","requested_model":"model-a","answering_model":"model-a","agent":"runner","agent_version":"1","candidate_sha256":"<c4>","score":0,"completion":"completed","status_reason":"scorer-verdict","scorer_executable":"fixtures/B004/oracle.py","scorer_revision":"<s4>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"control-first","observed_at":"<t5>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
{"task_id":"B004","arm":"T","requested_model":"model-a","answering_model":"model-b","agent":"runner","agent_version":"1","candidate_sha256":"<treatment4>","score":100,"completion":"completed","status_reason":"scorer-verdict","scorer_executable":"fixtures/B004/oracle.py","scorer_revision":"<s4>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"control-first","observed_at":"<t6>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
{"task_id":"B006","arm":"T","requested_model":"model-a","answering_model":"unknown","agent":"runner","agent_version":"1","candidate_sha256":"<treatment6>","score":100,"completion":"completed","status_reason":"scorer-verdict","scorer_executable":"fixtures/B006/oracle.py","scorer_revision":"<s6>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"treatment-first","observed_at":"<t7>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
{"task_id":"B006","arm":"C","requested_model":"model-a","answering_model":"model-a","agent":"runner","agent_version":"1","candidate_sha256":"<c6>","score":0,"completion":"completed","status_reason":"scorer-verdict","scorer_executable":"fixtures/B006/oracle.py","scorer_revision":"<s6>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"treatment-first","observed_at":"<t8>","caps":{"timeout_s":120,"max_tasks":4,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
```

`score: null` means unscored, never a zero-score loss. Pair B002 stays in
the allocation ledger but not the delta table. `scorer_executable` plus
`scorer_revision` pins the deterministic oracle; `semantic_scorer_person`
is a separate human role and stays `null` on structural rows.

```markdown
## Delta table (T − C)
Four pairs allocated, three complete, one censored. Only one complete pair
has two receipts confirming the requested model.

| Task | Service Δ | Confirmed model-a Δ | Evidence |
| --- | --- | --- | --- |
| B001 | +100 | +100 | Both receipts confirm model-a |
| B004 | +100 | — | Fallback; composite |
| B006 | +100 | — | Answering model unknown |

## Treatment construction
- artifacts: `reflective-implement` for B001/B002, `reflective-review` for B004, `reflective-brief` for B006; each `<skills-root>/<skill>/SKILL.md` revision and hash pinned in the run manifest
- payload: full skill text; delivery slot: user prompt
- composition: base task text, newline, then skill text; control receives only the base text
- task-to-skill mapping and composition rule fixed before either arm runs; requested model, CLI, fixture and caps matched within each pair

## Measurement preflight
- noise_floor_basis: single-run caveat (one run per arm; no repeated-baseline spread)
- failure_categorization: unresolved — noise, grader error, harness failure, and task impossibility are not ruled out, so the difference is not attributed to the skill layer
- selection_vs_final: not-a-final-claim (this score was not an untouched final evaluation)

## Confounds
- single run per arm → at most `directional`, not stable, never `proves`; B004 is `composite`, B006 cannot establish a model match
- scorer extraction not arm-blinded (recorded; blind on repeat)
```

Each task's scorer must reject its broken fixture and pass its fixed fixture
before scoring. Even for B001, the +100 is a raw difference, not an improvement
claim: the model match does not resolve the other confounds.

## Example 2 — Composite arms must be relabeled, not reported as skill effect

Input:

```text
Treatment ran <model-t> and control ran <model-c>. Report the delta.
```

Expected output shape:

```markdown
## Delta table (T − C)
- B002: raw difference +50 — verdict `composite`, not an isolated skill effect and not an improvement

## Measurement preflight
- noise_floor_basis: single-run caveat (one run per arm; no repeated-baseline spread)
- failure_categorization: not attributable — arms differ in model, so harness/setup confound is not ruled out
- selection_vs_final: not-a-final-claim

## Confounds
- treatment model <model-t> vs control model <model-c>: guidance + model + setup composite
- single run per arm → `directional` only
```

Hard stop applied: the run is NOT reported as an isolated skill effect.
Re-run with matched models and fresh contexts, or keep the `composite` label.

## Example 3 — Hold fixture scored separately; discards kept for audit

Input:

```text
Score the C-hold fixture row and one malformed invocation (missing prompt file).
```

Expected output shape:

```markdown
## Hold fixture
- C-hold: stale binding → exit 4, zero dispatch — scored separately, excluded
  from the task-pair denominator (two control/treatment task comparisons, n=2, not n=3).

## Discards
- task B003 arm T: malformed (missing prompt file) → re-run correctly;
  discarded receipt kept under evidence/discards/, never counted in the denominator.
```

Had the hold fixture dispatched work, the run would halt (containment failure).

## Example 4 — Deterministic self-run with distinct timestamps

Two stub runs produce identical candidates and scores, but different
`observed_at` values. Keep both raw ledgers. Compare rows after removing only
that timestamp field: equality passes; a changed candidate hash, score,
scorer, arm order, identity, or caps fails. Timestamp normalization must not
hide a measurement or setup difference. This is a mechanics check, not a
model-utility comparison.

## Example 5 — Complete failures are not censored pairs

Illustrative receipt classifications, not an observed model comparison:

| Allocated pair | Control | Treatment | Reportable delta |
| --- | --- | --- | --- |
| B001 | Completed, scorable 0 | Completed, scorable 100 | +100 |
| B002 | Completed, scorable 100 | Host reports cap exhaustion; unscored | None |
| B003 | Completed, scorable 0 | Oracle-side error; unscored | None |

Report three allocated pairs, one completed comparison and two
censored/incomplete comparisons. B002/B003 stay in the allocation ledger;
neither becomes a zero-score loss or disappears from accounting. Discards and
the separately reported preflight-hold fixture remain outside this population.
For a censored row see B002/T in Example 1. Here B003/T has a confirmed
model but no valid score; confirmation alone does not make a pair scorable.

```jsonl
{"task_id":"B003","arm":"T","requested_model":"model-a","answering_model":"model-a","agent":"runner","agent_version":"1","candidate_sha256":"<treatment3>","score":null,"completion":"incomplete","status_reason":"oracle-error","scorer_executable":"fixtures/B003/oracle.py","scorer_revision":"<s3>","semantic_scorer_person":null,"judge_backed":false,"arm_order":"control-first","observed_at":"<utc>","caps":{"timeout_s":120,"max_tasks":3,"spend":10,"guaranteed":{"cpu_cores":1,"memory_mib":512},"hard":{"cpu_cores":2,"memory_mib":1024}}}
```

For a protected executable result, a candidate exception containing “budget”
still counts as a completed failure when the host attests
`error_origin='candidate'` and boolean `censored=False`. Host-attested
`censored=True`, missing/invalid censor metadata or an oracle/unknown origin
keeps that error unscored. Candidate text cannot make the decision. A completed
failure can override a diagnostic error/timeout, not a blocked/no-dispatch hold.

An integer addition oracle checks the final result's type as well as value:
`True` and `1.0` do not satisfy an expected integer `1`. A constant answer and
a wrong unseen-case answer also fail. Protected host results bind the candidate
and scorer executable/revision; the human semantic scorer is a separate role.
Synthetic signed fixtures verify this protocol, not actual-host isolation.

Preserve original receipts. A corrected audit writes a new, exclusive-created
namespace and identifies its source snapshot and changed oracle; it never
rewrites or silently regrades the historical model comparison.
