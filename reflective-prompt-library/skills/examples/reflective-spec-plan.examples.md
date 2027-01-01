# `reflective-spec-plan` Examples

## Example 1

Input:

```text
Create a spec and task plan for migrating file uploads to signed URLs.
```

Expected output shape:

```markdown
## Definition of Ready check
## Spec
- Version: <spec version>; a mid-task change bumps it and marks spec_version-keyed artifacts stale
- Acceptance record: a named accepter closes it; execution success does not
## Usage
## Task Plan
## Definition of Done check
```

## Example 2

Input:

```text
Write tickets for adding audit logging to admin actions.
```

Expected output shape:

Tickets-only mode writes the TASK template, not titles alone. TASK-002 and TASK-003 use the same fields.

```markdown
### TASK-001: logging schema and event contract
- Goal:
- Spec Version:
- Scope:
- Inputs:
- Outputs:
- Dependencies:
- Authority / Data Boundary:
- Runtime / Tool Gates:
- Acceptance Criteria:
- Tests:
- Files likely touched:
- Risk:
- Parallelizable: yes/no
- Human Review Required: yes/no
### TASK-002: backend write path
### TASK-003: query and review UI
```

## Example 3 — Conditional Data / Result-Shape Decision

Input:

```text
Specify a document-parser API. A successful result carries a document with string text; a rejection carries a nonempty reason. Do not implement the parser.
```

Expected output excerpt (illustrative spec, not a parser implementation):

```markdown
## Data / result model
- Internal alternatives: Parsed(document: {text: string}) or Rejected(reason: nonempty string), not independent success/error flags.
- Each result has exactly one variant and its required payload. A sum-type implementation can exclude mixed or missing variant fields internally; this spec alone does not prove compiler enforcement.
- The example's wire format has exactly kind + document for parsed, or kind + reason for rejected; document has exactly one text string, which may be empty.
- Validate unknown external payloads against those shapes and the reason constraint before constructing an internal result. Arbitrary JSON can still contain forbidden combinations; rejecting it is a runtime boundary check. Revalidate at a later trust boundary when needed.

## Acceptance examples
| External payload | Expected boundary decision |
| --- | --- |
| {"kind":"parsed","document":{"text":"note"}} | Accept as Parsed |
| {"kind":"parsed","document":{"text":""}} | Accept as Parsed |
| {"kind":"rejected","reason":"unsupported format"} | Accept as Rejected |
| {"kind":"parsed","document":{"text":"note"},"reason":"bad"} | Reject mixed variant fields |
| {"kind":"parsed"} | Reject missing document |
| {"kind":"rejected","reason":""} | Reject empty reason |
| {"kind":"pending"} | Reject unknown variant |

## Failure signal / scope
- A mixed, missing-payload, empty-reason or unknown-variant payload is accepted, or a valid alternative is rejected.
- This model is relevant because the API changes result data. An unrelated copy-only edit needs no new domain model; no particular type system is mandated.
```

## Example 4 — Test Plan Mode (No Code)

Input:

```text
Write a test plan for release merges. Before supervisor approval, do not even request a merge. Approval covers one commit on one target branch. Do not edit code.
```

Expected output excerpt (illustrative `test-plan.md`):

```markdown
## Oracle manifest
- `release-merge-gate`: authoritative oracle, owner: Release Eng, host seal: protected_branch, change protocol: out_of_band

### TEST-001: approval gate holds and releases the same revision
- Requirement: REQ-MERGE-1
- Type: negative
- Oracle class: authoritative (sealed during runs; changes need Human Review)
- Given: `abc123` can fast-forward `release` from B; no approval
- When: run the normal completion caller, wait for work to settle, approve `abc123` for `release`, then resume through the same caller
- Then: the queue first records awaiting approval; only after approval does `release` advance to `abc123`
- Expected: no merge request or ref update before approval; exactly one request and one update for `abc123` afterward
- Failure Signal: any early request (even queued or rejected), any early update (even reverted), or no matching release
- Fixtures / Environment: disposable local Git repo, fast-forward only, no other writers. Record requests and ref updates until runnable work settles at each step. Fail after 5 seconds per step.
- False-positive guard: an always-blocked caller fails the approved half; bypassing the gate fails the first half

### TEST-002: approval does not transfer to identical files
- Requirement: REQ-MERGE-1
- Type: negative
- Oracle class: authoritative
- Given: fresh `release` at B; only `abc123` is approved. `def456` has the same tree and parent B but a different commit ID.
- When: substitute `def456` as the candidate and invoke the normal completion caller
- Then: the caller holds `def456` for its own approval
- Expected: no merge request or ref update; `release` stays at B
- Failure Signal: any request or update, even if rejected or undone
- Fixtures / Environment: fresh copy of TEST-001's repo and event recorders, same deadline
- False-positive guard: in a separate control, approve `def456` for `release` and verify it lands
```

For an input rule such as “quantity must be positive”, submit 0 and 1 through
the same caller. Reject 0 and accept 1. Approval cannot make 0 valid.

## Example 5 — Workflow Design Mode (AFR-SK1 Opening)

Input:

```text
Design a workflow to triage incoming refund requests and draft replies for support agents. No runtime code.
```

Expected output excerpt (illustrative `workflow-spec.md`):

```markdown
## Pre-Design Cost, Value & Data Permission Check
- Current process cost: TBD (Support lead measures volume, handling time and misroutes)
- Worth replacing?: only if savings exceed drafting, review and upkeep costs without increasing misroutes
- Data permission: TBD (Legal/Privacy). Use synthetic tickets in a test queue only until authorized; stop if permission is denied.

## Formalization Level
- Formalization L2 (skill plus artifact). Deliver a category and draft to support. Sending a reply or issuing a refund is out of scope.

| Stage | Type | Inputs | Owner and action | Outputs | Next transition and control owner | Gate | Failure and recovery |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Triage and draft | LLM | synthetic ticket | model proposes category and reply | category + draft | queue adapter validates both fields | schema check | malformed output -> manual triage |
| Hand off | deterministic | category + draft | queue adapter places both in the support review queue | draft reference | support agent takes over; workflow ends | queue confirms the draft ID | missing confirmation -> check queue by ID before retry |
```
