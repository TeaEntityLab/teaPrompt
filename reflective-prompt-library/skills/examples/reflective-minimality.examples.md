# `reflective-minimality` Examples

## Example 1

Input:

```text
I need a PermissionManager class with a role hierarchy, caching layer, and audit-logging interface for the new feature.
```

Expected output shape:

```markdown
## Minimality Decision
- **skip**: PermissionManager class — existing auth middleware handles this
## Cut List
- PermissionManager class, role-hierarchy abstraction, caching layer,
  audit-logging interface
## Allowed Work
- one guard function in the route handler, ~5 lines
## Safety Floor
- existing auth checks must remain
## Verification
- existing auth tests pass
```

## Example 2

Input:

```text
We should add a validation library to handle the form data.
```

Expected output shape:

```markdown
## Minimality Decision
- **reuse**: use the built-in validator or platform constraint, not a new dependency
## Cut List
- new library dependency
## Allowed Work
- one check per field type, using the standard library or a constraint the platform already has
## Safety Floor
- validation coverage must match the existing test suite
## Verification
- one minimal check per field type
```

## Example 3 — Complexity-Only Review & Debt Marker

Input:

```text
Review this diff for unnecessary complexity only.
```

Expected output shape:

```markdown
src/csv_export.py:L18: stdlib: hand-rolled quoting loop. Use csv.writer.
src/csv_export.py:L42: yagni: ExporterFactory with one concrete class. Call export_csv() directly.
net: -34 lines, -0 deps possible.
```

Intentional shortcut marker format (near the code):

```text
# ponytail: ceiling=10k rows per export; upgrade_when=streaming export required by P95 > 5s
```
