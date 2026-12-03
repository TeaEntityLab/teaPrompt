# `reflective-review` Examples

## Example 1 (End-to-End Worked Review)

Input (fictional diff and evidence packet):

```text
Review revision a1b2c3d against the acceptance criteria: reject expired or expiry-less session tokens and preserve backward-compatible /v1/profile responses.
PR note: "Updated auth middleware to reject expired JWTs, verified all edge cases pass, and confirmed 40% p99 latency drop per benchmark report."
Diff excerpt summary: verify_token rejects an expired timestamp when present but accepts a missing expiry.
CI receipt: tests/test_auth.py::test_expired_token passed on a1b2c3d. The packet contains no omitted-expiry or profile-compatibility test.
Benchmark evidence: vendor microbenchmark on synthetic single-key payloads; no measurement on a1b2c3d.
```

Expected output:

```markdown
Mode: Code Review (secondary: AI Output / Evidence Review)
Verification channels: static diff review and supplied fixture test receipt; no independent local benchmark.

## Findings
- `src/auth/middleware.py`:L44: High — `verify_token()` accepts a missing expiry, violating the expiry-required acceptance criterion.
- `PR note` claim ("40% p99 latency drop per benchmark report"): Medium — Four-Dimension evidence failure (**Attribution/Process** + **Extrapolation**): the cited 40% figure comes from an unverified vendor microbenchmark on synthetic single-key payloads, with no local load-test run on this branch.
- `tests/test_auth.py`:L88: Medium — `test_expired_token` covers past timestamps only; missing test for omitted `exp` claim and `/v1/profile` schema compatibility.

### Claims Ledger
| Claim | Checked How | Status |
| --- | --- | --- |
| Expired timestamp rejected | Reviewed `src/auth/middleware.py:L40-L46` and the supplied passing expiry-test receipt for this revision | `verified` for that case |
| All edge cases pass | The changed conditional accepts a missing expiry; the supplied test covers only expired timestamps | `refuted` |
| 40% p99 latency drop | Checked cited vendor blog summary; no local benchmark artifact or branch measurement exists | `unverifiable` |

## Traceability
| Acceptance Criteria | Artifact Evidence | Test Evidence | Status |
| --- | --- | --- | --- |
| Reject expired or expiry-less session tokens | `src/auth/middleware.py:L40-L46` accepts a missing expiry | Supplied receipt covers past `exp` only | Fail |
| Preserve `/v1/profile` backward compatibility | `src/routes/profile.py` untouched in diff | No `/v1/profile` regression test executed | Unverified |

## Declined to Judge
- OAuth2 refresh-token rotation schedule — outside this PR's session-validation acceptance criteria; owned by Security Architecture lead.

## Required Fixes
1. Treat missing or non-numeric `exp` claims in `src/auth/middleware.py:L44` as invalid (`401 Unauthorized`), and add unit tests for missing `exp` and `/v1/profile` response shape.
2. Remove the unverified "40% p99 latency drop" claim from the PR release note (or attach a reproducible branch benchmark artifact).

## Decision
**Request changes** (bound to commit `a1b2c3d`; re-review required after code/test changes).

## Residual Risks
- Clock skew across auth nodes (e.g., ±30s leeway) is unspecified in the acceptance criteria and untested.
```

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
