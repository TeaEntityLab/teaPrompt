# `reflective-brief` Examples

## Example 1

Input:

```text
INV-7@r3: We need a local stock CSV preview for A17 (0) and B42 (5).
The old importer reads sku and qty; the new one reads item_id and qty.
Local checks are allowed. Only the inventory owner can approve column changes.
What would you ask the owner, and how would you check the result? Don't edit or publish.
```

Worked brief before the owner replies:

```markdown
## Goal
Keep the existing stock import working while adding support for the new reader.
## Why
Renaming sku would solve only the new reader's problem.
## Intended Outcome (JTBD)
Both readers recover the same two original stock records from one preview.
## Assumptions
- confirmed: the two readers use different ID column names.
- open: both accept an additional column. Check this locally, not by asking the owner.
## Authority / Missing Data Notes
The task specifies both column mappings but contains no owner decision on adding a column.
## Scope
- In: compare the mappings and propose a local check.
- Out: editing the file now, changing either importer, publishing.
## Inputs / Outputs
Source: A17 = 0, B42 = 5. Output now: one decision request and a pass/fail check.
## Failure Conditions
An ID is missing, a quantity changes, or either reader rejects the file.
## Acceptance Criteria
Read the same preview via (sku, qty) and (item_id, qty). Each must yield
exactly A17 = 0 and B42 = 5, once each. Compare with the source, not just each other.
## Falsifiability
If both readers silently drop A17, their outputs agree but the preview fails.
## Minimal Plan
If approved, keep sku, add item_id with the same IDs and check both readers locally.
## Human Review Triggers
Only the inventory owner can approve a column change for this revision.
## Next Action
Ask: May I add item_id alongside sku in the INV-7@r3 local preview?
```

Stop here for advice only. For a separate request with owner approval, see the [local preview](reflective-implement.examples.md#example-1). If no answer arrives, [hand off the open decision](reflective-handoff-retro.examples.md#resume-a-blocked-csv-change), not an assumed approval.

## Example 2

Input:

```text
Can we add AI to this workflow?
```

Use the same headings for a vaguer request. Record unknowns rather than inventing a use case.

```markdown
## Goal
## Why
## Intended Outcome (JTBD)
## Assumptions
- status is `open`, `confirmed`, `refuted`, or `stale`
- reversible assumption stated explicitly
## Authority / Missing Data Notes
- missing fields are marked unknown, not inferred, and name an owner
- before any clarification, name the local evidence checked and the material fork left unresolved
## Scope
- In:
- Out:
## Inputs / Outputs
## Failure Conditions
## Acceptance Criteria
## Falsifiability
## Minimal Plan
## Human Review Triggers
## Next Action
- one narrow experiment with measurable acceptance criteria
```
