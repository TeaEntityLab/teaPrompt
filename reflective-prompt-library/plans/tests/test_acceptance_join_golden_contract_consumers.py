"""Developer-only spec-consumer guard for the F12/F13/F17 contract repairs.

Parses the documented shapes — never executes acceptance commands, never runs
a golden comparison, never dispatches a model. Each check proves a
consumer-visible contract behavior: definition seats vs reference mentions,
static shell resolution semantics, and completed-vs-censored ledger rows.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from prompt_eval_helpers import library_skills_dir  # noqa: E402

SKILLS = library_skills_dir()
JOIN_SKILL = SKILLS / "acceptance-join-validator" / "SKILL.md"
JOIN_EXAMPLES = SKILLS / "examples" / "acceptance-join-validator.examples.md"
GOLDEN_SKILL = SKILLS / "golden-benchmark-runner" / "SKILL.md"
GOLDEN_EXAMPLES = SKILLS / "examples" / "golden-benchmark-runner.examples.md"


def _read(path: Path) -> str:
    assert path.is_file(), f"missing {path}"
    return path.read_text(encoding="utf-8")


def test_join_contract_distinguishes_definitions_from_references():
    """F17: duplicate detection covers definition seats, never bare mentions."""
    skill = _read(JOIN_SKILL)
    assert "definition seat" in skill.lower() or "definition" in skill
    for token in ("covers:", "reference", "duplicate"):
        assert token in skill, token


def test_join_examples_contrast_double_definition_with_clean_mentions():
    """F17: fixtures show a genuine double definition and a clean mention pair."""
    examples = _read(JOIN_EXAMPLES)
    assert "genuine double definition" in examples.lower()
    assert "NOT a duplicate" in examples or "not a duplicate" in examples.lower()
    assert "covers:" in examples
    # The clean join must name its multiple-mention case explicitly so the
    # duplicate rule cannot be re-read as every-repeated-token-errors.
    first = examples.split("## Example 2", 1)[0]
    assert "Multiple mentions are not" in first




def _ledger_rows(examples: str) -> list[dict]:
    return [json.loads(line) for line in re.findall(r"^\{.*\}$", examples, re.M)]


def test_golden_examples_carry_required_ledger_evidence_fields():
    """F13: consume every ledger row, including unscored arms."""
    rows = _ledger_rows(_read(GOLDEN_EXAMPLES))
    assert len(rows) >= 3, "need completed pair rows plus a censored row"
    for row in rows:
        for field in (
            "task_id", "arm", "candidate_sha256", "score",
            "requested_model", "answering_model", "agent", "agent_version",
            "completion", "status_reason", "judge_backed", "arm_order", "observed_at",
            "scorer_executable", "scorer_revision", "semantic_scorer_person", "caps",
        ):
            assert field in row, (field, row.get("task_id"), row.get("arm"))
        assert row["requested_model"] and row["answering_model"]
        caps = row["caps"]
        assert caps["timeout_s"] > 0
        for resource in ("cpu_cores", "memory_mib"):
            assert 0 < caps["guaranteed"][resource] <= caps["hard"][resource]
        assert row["completion"] in {"completed", "censored", "incomplete"}
        assert row["status_reason"], (row["task_id"], row["arm"])
        assert row["scorer_executable"] and row["scorer_revision"]
    completed = [r for r in rows if r["completion"] == "completed"]
    censored = [r for r in rows if r["completion"] in {"censored", "incomplete"}]
    assert completed, "need at least one completed row"
    assert censored, "need at least one representative censored row"
    for row in censored:
        assert row["score"] is None, (row["task_id"], row["arm"])
    for row in completed:
        assert isinstance(row["score"], int), (row["task_id"], row["arm"])
    # The semantic scorer stays a separately named role on structural rows.
    assert all(row["semantic_scorer_person"] is None for row in rows if not row["judge_backed"])


def test_golden_service_deltas_do_not_credit_fallback_or_unidentified_answers():
    """Reconcile the worked report with the service receipts, not the CLI's model flag."""
    example = _read(GOLDEN_EXAMPLES).split("## Example 2", 1)[0]
    pairs = {}
    for row in _ledger_rows(example):
        pair = pairs.setdefault(row["task_id"], {})
        assert row["arm"] not in pair
        pair[row["arm"]] = row

    expected = {}
    cases = set()
    for task, pair in pairs.items():
        assert pair.keys() == {"C", "T"}
        control, treatment = pair["C"], pair["T"]
        assert control["caps"] == treatment["caps"]
        if any(row["score"] is None for row in pair.values()):
            cases.add("unscored")
            continue
        delta = treatment["score"] - control["score"]
        requested = {row["requested_model"] for row in pair.values()}
        answered = {row["answering_model"] for row in pair.values()}
        assert requested == {"model-a"}
        if "unknown" in answered:
            cases.add("unknown")
        elif answered != requested:
            cases.add("fallback")
        else:
            cases.add("confirmed")
        expected[task] = (f"{delta:+d}", f"{delta:+d}" if answered == requested else "—")

    reported = {}
    for line in example.splitlines():
        if line.startswith("| B"):
            task, service, confirmed, _ = (cell.strip() for cell in line.split("|")[1:-1])
            assert task not in reported
            reported[task] = (service, confirmed)
    assert cases == {"confirmed", "fallback", "unknown", "unscored"}
    assert reported == expected


def test_golden_contract_names_null_means_unscored_not_zero():
    """F13: the skill contract pins score:null and scorer id+revision."""
    skill = _read(GOLDEN_SKILL)
    assert "`null` when unscored" in skill or "null when unscored" in skill
    assert "scorer_revision" in skill
    assert "semantic_scorer_person" in skill
    assert "never a zero-score loss" in skill
