# `reflective-review` Examples

## Example 1 (End-to-End Worked Review)

Input (fictional evidence packet):

```text
Review revision a1b2c3d against the acceptance criteria: reject expired or expiry-less session tokens and preserve backward-compatible /v1/profile responses.
PR note: "Updated auth middleware to reject expired JWTs, verified all edge cases pass, and confirmed 40% p99 latency drop per benchmark report."
Probe log on a1b2c3d, otherwise valid tokens: expired exp -> rejected; missing exp -> accepted.
CI receipt on a1b2c3d: tests/test_auth.py::test_expired_token PASSED (past timestamp).
Benchmark excerpt: vendor reports 40% lower p99 on synthetic single-key payloads.
No baseline revision, profile comparison, profile test receipt or branch benchmark supplied.
```

Expected output:

```markdown
Mode: Code Review (secondary: AI Output / Evidence Review)
Verification channels: supplied probe log, CI receipt and benchmark excerpt. No independent reproduction or baseline comparison.

## Findings
- High [origin unknown — no baseline] — `a1b2c3d` accepts an otherwise valid token without `exp`. This fails acceptance regardless of when it began.
- Medium [origin unknown — no prior report] — the PR note attributes a vendor's 40% p99 result to this revision. Neither the measurement process nor the workload supports that extrapolation.
- Medium [origin unknown — no baseline] — the packet does not establish `/v1/profile` compatibility. Missing evidence does not show that a test was never run.

### Claims Ledger
| Claim | Checked How | Status |
| --- | --- | --- |
| Expired timestamp rejected | Probe and passing CI receipt for a past timestamp on `a1b2c3d` | `verified` for that case |
| All edge cases pass | The missing-expiry probe returned accepted | `refuted` |
| 40% p99 latency drop on this revision | The supplied excerpt measures a vendor workload, not this revision | `unverifiable` |
| `/v1/profile` remains backward compatible | Neither a response comparison nor a compatibility receipt was supplied | `unverifiable` |

## Traceability
| Acceptance Criteria | Artifact Evidence | Test Evidence | Status |
| --- | --- | --- | --- |
| Reject expired or expiry-less session tokens | Probe log: missing expiry accepted | CI receipt covers past `exp` only | Fail |
| Preserve `/v1/profile` backward compatibility | No response comparison supplied | No compatibility receipt supplied | Unverified |

## Declined to Judge
- None. Profile compatibility was checked but could not be verified.

## Required Fixes
1. Reject missing `exp`, supply a passing regression check and correct the PR note's edge-case claim.
2. Provide evidence comparing `/v1/profile` responses against the supported contract.
3. Remove the 40% claim or attach a reproducible benchmark for this revision.

## Decision
**Request changes** (bound to commit `a1b2c3d`; re-review required after code/test changes).

## Residual Risks
- The packet does not establish behavior at the exact expiry boundary.
```

Attribution control: if the same missing-expiry probe also passed the token on
the baseline, the defect is `pre-existing`. If the baseline rejected it, the
defect was `introduced by this change`. Neither result changes the current failure.

## Example 2

Input:

```text
Review this plan for acceptance and flag overengineering as one angle.
```

Expected output shape:

```markdown
Mode: Plan/Spec Review
## Findings
- missing gate / strictness mismatch / unnecessary workflow depth
## Traceability
| Acceptance Criteria | Artifact Evidence | Test Evidence | Status |
## Declined to Judge
- <behavior set aside as out of scope> — <reason; who rules on it> (or "None")
## Required Fixes
## Decision
## Residual Risks
```
Note: a complexity-only pass with no acceptance or merge verdict routes to `reflective-minimality` and uses its cut format without implying merge approval; combine both when the ask includes correctness or test adequacy.


## Example 3

Input:

```text
Review this PR description: "Refactored the cache layer and added an eviction test. All edge cases are tested and the suite passes."
```

Expected mid-review Claims Ledger shape (illustrative rows showing ledger literals, not proof of this PR):

```markdown
| Claim | Checked How | Status |
|---|---|---|
| cache layer refactored; public API text unchanged (behavior preservation still unproven) | diff read (example); public API text compared | verified |
| this PR added an eviction test | inspected the full diff: only the cache implementation changed | refuted |
| all edge cases tested | no new eviction test in the diff; inspect existing tests for an assertion about **which key** was evicted. Finding one establishes that case, not all edge cases. | unverifiable |
| tests passing | CI output read: example run showed suite green on 2026-09-30 (example) | verified |
```
