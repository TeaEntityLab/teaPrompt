# `reflective-implement` Examples

## Example 1

Input:

```text
INV-7@r3: Owner reply D7 approves adding item_id alongside sku in the local
preview only. Prepare preview.csv for A17 (0) and B42 (5). Check both ID
columns against the original stock quantities. Do not publish.
```

This is the approved branch of the [stock brief](reflective-brief.examples.md#example-1). Without D7, the column change stays paused. For this exercise, save the [D7 candidate](reflective-handoff-retro.examples.md#resume-a-blocked-csv-change) as `preview.csv` in an empty scratch directory. Run this read-only check there:

```bash
python3 - <<'PY'
import csv
import hashlib
import io
from pathlib import Path

data = Path("preview.csv").read_bytes()
reader = csv.DictReader(io.StringIO(data.decode("utf-8"), newline=""))
if sorted(reader.fieldnames or []) != ["item_id", "qty", "sku"]:
    raise SystemExit("Expected exactly sku, item_id and qty")
rows = list(reader)
if any(None in row or None in row.values() for row in rows):
    raise SystemExit("Expected three fields in each row")
for key in ("sku", "item_id"):
    pairs = sorted((row[key], row["qty"]) for row in rows)
    if pairs != [("A17", "0"), ("B42", "5")]:
        raise SystemExit(f"{key}: unexpected stock {pairs}")
    print(key, pairs)
print("sha256", hashlib.sha256(data).hexdigest())
PY
```

Try removing `sku` and its values, then separately try dropping the zero-stock row. Both must fail. The digest identifies the bytes read, not who approved them.

Illustrative report for the intact candidate, **not a run receipt**:

```markdown
## Goal
Preserve both column mappings in one local preview for INV-7@r3.
## Files Changed
preview.csv only.
## Implementation Summary
D7 permits adding item_id. Kept sku because the old reader still needs it.
## Acceptance Criteria Status
Both column projections match the source. Importer compatibility remains unverified.
## Tests / Checks Run
The local CSV check returned A17 = 0 and B42 = 5 for each ID column.
Attach the printed digest to the task with the two results.
## Failures or Skipped Checks
No importer binaries were supplied; neither application was run.
## Residual Risks
An importer may reject extra columns even if the named fields are correct.
## Next Action
Run both importers locally against those same bytes before claiming compatibility.
D7 does not authorize publishing or removing sku in a later revision.
```

## Example 2

Input:

```text
Tests are failing after my refactor. Help recover.
```

Expected output shape:

```markdown
## Step
## Evidence
## Error Type
## Root Cause
## Correction
## Next Action
## Verification
## Anti-regression Rule
```

## Example 3

Input:

```text
Migrate the three report exporters to the new formatter API. Keep output identical.
```

Expected mid-task State Ledger shape:

```markdown
| Item | Status | Evidence |
|---|---|---|
| csv exporter migrated | verified | exporter tests pass, diff reviewed |
| pdf exporter migrated | failed | golden file mismatch on footer |
| xlsx exporter migrated | pending | |
| output identical for all three | pending | blocked on pdf fix |
```
