# features/ — TeaPrompt verification map

Companion to `../VERIFY.md`. One file per feature area; each carries
`source_commit` / `last_verified_at` / `verification_status` metadata.

| File | Area | Drive surface |
| --- | --- | --- |
| `test-suite.md` | Governance pytest suite | `plans/tests/` — current source/date/count and drive receipt in `test-suite.md`; initial 1290-test snapshot remains labeled there |
| `validators.md` | Standalone gate scripts | 7 `validate_*.py` + `lint_skills.py` (8 scripts) |
| [route-evals.md](route-evals.md) | Routing paraphrase evals | 3 seeded gates via `route_paraphrase_eval.py`; 2 independent measurements via `make route-holdout` |
| `registry.md` | Skill registry cardinality | `validate_skill_examples.py` lists |

Maintenance rule: event-driven. Re-verify a feature file when its covered
source changes; bump `source_commit` / `last_verified_at`. A
`verification_status: failed` means the repo changed — classify before
editing the map.
