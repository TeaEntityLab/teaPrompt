# `reflective-dispatch` Examples

## Example 1

Input:

```text
We need to redesign onboarding flow, maybe new APIs, maybe policy updates. Help me choose the process first.
```

Expected output shape:

```markdown
Mode: routing
Strictness: L2
Goal: select execution lane for onboarding redesign
Assumptions: current APIs can be changed
Workflow: reflective-brief -> reflective-spec-plan
Route Confidence: medium
Enhancements Enabled: brief before planning
Enhancements Available: risk gate if policy/auth scope appears (deferred: no policy change is in scope yet, so the gate waits)
Human Review: required if policy/auth scope expands
Next Action: produce brief with scope and acceptance criteria
```

## Example 2

Input:

```text
Patch this auth permission bug in production today.
```

Expected output shape:

```markdown
Mode: routing
Strictness: L4
Goal: fix auth bug safely
Assumptions: production impact likely
Workflow: reflective-risk -> reflective-implement -> reflective-review
Route Confidence: high
Enhancements Enabled: risk gate, rollback planning, review
Enhancements Available: security review after the bounded patch (deferred: the patch stays inside the auth bug; a wider audit is a follow-on)
Human Review: required before production action
Next Action: create dry-run and rollback gate
```

## Example 3 — L1 Fast Path

Input:

```text
Quick question: should our README badge say "MIT" or "MIT License"? Just recommend one; no edits or deep lookup needed.
```

Expected output shape:

```markdown
Mode: routing
Strictness: L1
Goal: recommend short badge wording with no state change
Assumptions: repository license is already MIT and no repo edit is requested
Workflow: prompt-only
Route Confidence: high
Enhancements Enabled: none
Enhancements Available: reflective-research (deferred: high context_load; single low-risk wording question needs no external lookup)
Human Review: not required
Next Action: answer directly with the recommended badge label and brief reason
```

