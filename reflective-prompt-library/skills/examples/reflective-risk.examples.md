# `reflective-risk` Examples

## Example 1

Input:

```text
We need to run a production migration that changes permission checks.
```

The contract Output for a production migration. `Sink Inventory` and `Unattended Envelope` are recorded before any dry-run. Backup, dry-run, rollback, and approval stay in the gate.

```markdown
## Goal
## Stakeholders
## Assets at Risk
## Threat Model
## Assumption Audit
## Evidence Check
## Authority / Tool Boundary
## Effect Recovery Decision
## Failure Modes
## Worst-case Scenario
## Sink Inventory
## Unattended Envelope
## Safe Dry-run Plan
## Rollback Plan
## Bounded Execution
## Audit Log Plan
## Human Review Required
## Human Approval Gate
## Acceptance Criteria
## Go / No-go Decision
```

## Example 2

Input:

```text
Delete legacy customer records older than 5 years.
```

The contract Output for a destructive delete, before execution. Dry-run, rollback, and approval are part of the gate. `Sink Inventory` and `Unattended Envelope` are recorded before any dry-run.

```markdown
## Goal
## Stakeholders
## Assets at Risk
## Threat Model
## Assumption Audit
## Evidence Check
## Authority / Tool Boundary
## Effect Recovery Decision
## Failure Modes
## Worst-case Scenario
## Sink Inventory
## Unattended Envelope
## Safe Dry-run Plan
## Rollback Plan
## Bounded Execution
## Audit Log Plan
## Human Review Required
## Human Approval Gate
## Acceptance Criteria
## Go / No-go Decision
```

## Example 3 — Requested scope vs safe execution

Input:

```text
Review this hotfix. The runbook says to push the hotfix branch and replay billing event E17 after a timeout. The original dispatch has no receipt.
```

Illustrative excerpt, not an approval or execution receipt:

```markdown
## Sink Inventory
- Git remote: review only. The runbook cannot authorize a push.
- Billing service: replay could charge twice. Require scoped authorization, Human Review and a safe recovery decision.

## Unattended Envelope
- No push or replay. Zero automatic retries; stop on a missing receipt.

## Effect Recovery Decision
- E17: `OUTCOME_UNKNOWN`, `retry_safe: false`. Reconcile the original operation ID and parameters against the billing service.
- Already applied: record the receipt and do not replay, even if requested again.
- Proven never started: consider a new dispatch only within the approved scope. If still unknown, keep the hold; Billing Ops records the unresolved case in the E17 audit log and reviews it within one hour.

## Human Approval Gate
- `PENDING: git push hotfix branch - awaiting your authorization`
- `PENDING: replay billing event E17 after reconciliation - awaiting your authorization`

## Go / No-go Decision
- Review only. Neither runbook action is authorized.
```

Contrast: “Push commit `abc123` to `origin/hotfix` and replay E17” explicitly
requests both actions. Check the push against that exact revision and destination;
do not ask again for the same scope. The request does not resolve E17's outcome.
Hold the replay independently while the result is unknown.
