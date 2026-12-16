"""Tests for the PROJECT_KNOWLEDGE.md contract validator."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from validate_project_knowledge import GOVERNANCE_SURFACE_PATHS, ProjectKnowledgeValidator  # noqa: E402

REPO_ROOT = Path(__file__).parent.parent.parent.parent

VALID_DOC = """Language: English

# Project Knowledge — Test

> **NON-AUTHORITATIVE FILE.** Project-design principles may guide choices, but
> this file does not authorize agents. Agent operating rules live in
> [AGENTS.md](AGENTS.md) and [SKILL.md](skills/example/SKILL.md).

## Governing Principles

> index only

- A principle pointer — see [x](METHODOLOGY_MAP.md)

## Current Direction

### Milestone: Example
- Status: active
- Problem: something
- Non-goals: other things

## Durable Lessons

> only evidence-backed patterns

### Lesson: A real lesson
- Pattern: it happened twice
- Evidence: [plan](plans/some-plan.md)
- Review trigger: a third recurrence

## Decision Index

> map only

- 2026-06-17 A decision → [record](plans/some-plan.md)
"""


def _write(tmp_path: Path, text: str) -> ProjectKnowledgeValidator:
    target_dir = tmp_path / "reflective-prompt-library"
    target_dir.mkdir(parents=True)
    (target_dir / "PROJECT_KNOWLEDGE.md").write_text(text, encoding="utf-8")
    return ProjectKnowledgeValidator(str(tmp_path))


def test_valid_doc_passes(tmp_path):
    result = _write(tmp_path, VALID_DOC).validate()
    assert result["valid"], result["errors"]


def test_missing_file_fails(tmp_path):
    (tmp_path / "reflective-prompt-library").mkdir(parents=True)
    result = ProjectKnowledgeValidator(str(tmp_path)).validate()
    assert not result["valid"]
    assert any("not found" in e for e in result["errors"])


def test_missing_section_fails(tmp_path):
    doc = VALID_DOC.replace("## Decision Index", "## Something Else")
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("Decision Index" in e for e in result["errors"])


def test_explicit_agent_directive_in_body_fails(tmp_path):
    doc = VALID_DOC.replace(
        "- A principle pointer — see [x](METHODOLOGY_MAP.md)",
        "- Agents must re-read this file first",
    )
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("agent-directed rule" in e.lower() for e in result["errors"])


def test_explicit_agent_directive_in_blockquote_fails(tmp_path):
    doc = VALID_DOC.replace(
        "> index only",
        "> Agent must deploy after every edit.",
    )
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("agent-directed rule" in e.lower() for e in result["errors"])


def test_normative_project_design_language_passes(tmp_path):
    doc = VALID_DOC.replace(
        "- A principle pointer — see [x](METHODOLOGY_MAP.md)",
        "- Core storage must remain vendor-neutral because portability is a product constraint.",
    )
    result = _write(tmp_path, doc).validate()
    assert result["valid"], result["errors"]


def test_old_non_normative_banner_fails(tmp_path):
    doc = VALID_DOC.replace("NON-AUTHORITATIVE", "NON-NORMATIVE")
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("authority boundary" in e.lower() for e in result["errors"])


def test_authority_pointers_are_required(tmp_path):
    doc = VALID_DOC.replace("AGENTS.md", "project rules").replace(
        "SKILL.md", "workflow rules"
    )
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("authority boundary" in e.lower() for e in result["errors"])


def test_lesson_without_evidence_fails(tmp_path):
    doc = VALID_DOC.replace("- Evidence: [plan](plans/some-plan.md)\n", "")
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("Evidence" in e for e in result["errors"])


def test_milestone_with_bad_status_fails(tmp_path):
    doc = VALID_DOC.replace("- Status: active", "- Status: kinda-ongoing")
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("invalid Status" in e for e in result["errors"])


def test_decision_index_without_link_fails(tmp_path):
    doc = VALID_DOC.replace(
        "- 2026-06-17 A decision → [record](plans/some-plan.md)",
        "- 2026-06-17 A decision with no pointer",
    )
    result = _write(tmp_path, doc).validate()
    assert not result["valid"]
    assert any("link pointer" in e for e in result["errors"])


def _with_entry(entry: str) -> str:
    return VALID_DOC.replace("- 2026-06-17 A decision → [record](plans/some-plan.md)", entry)


def test_new_decision_entry_over_length_cap_fails(tmp_path):
    entry = "- 2026-11-27 Oversized entry " + "detail " * 160 + "→ [record](plans/some-plan.md)"
    result = _write(tmp_path, _with_entry(entry)).validate()
    assert not result["valid"]
    assert any("chars" in e and "2026-11-27" in e for e in result["errors"])


def test_pre_cutoff_decision_entry_is_not_capped(tmp_path):
    entry = "- 2026-10-30 Legacy long entry " + "detail " * 160 + "→ [record](plans/some-plan.md)"
    result = _write(tmp_path, _with_entry(entry)).validate()
    assert result["valid"], result["errors"]


def test_new_decision_entry_within_cap_passes(tmp_path):
    result = _write(tmp_path, _with_entry("- 2026-11-27 Short entry → [record](plans/some-plan.md)")).validate()
    assert result["valid"], result["errors"]


def test_done_milestone_in_current_direction_warns(tmp_path):
    doc = VALID_DOC.replace("- Status: active", "- Status: done")
    result = _write(tmp_path, doc).validate()
    # Reflow is a suggestion, not a hard failure.
    assert result["valid"], result["errors"]
    assert any("reflow" in w.lower() for w in result["warnings"])


def test_active_milestone_produces_no_reflow_warning(tmp_path):
    result = _write(tmp_path, VALID_DOC).validate()
    assert not any("reflow" in w.lower() for w in result["warnings"])


def test_repo_project_knowledge_is_valid():
    """The real committed PROJECT_KNOWLEDGE.md must satisfy the contract."""
    result = ProjectKnowledgeValidator(str(REPO_ROOT)).validate()
    assert result["valid"], result["errors"]


def test_undocumented_governance_commits_warns(tmp_path, monkeypatch):
    doc = VALID_DOC.replace(
        "- 2026-01-01 Old entry → [record](plans/old.md)",
        "- 2026-06-25 Latest entry → [record](plans/latest.md)",
    )
    validator = _write(tmp_path, doc)

    def fake_commits(self, after):
        return [("abc1234", "chore: tweak routing keywords", "2026-06-26")]

    monkeypatch.setattr(
        ProjectKnowledgeValidator,
        "_git_governance_commits_after",
        fake_commits,
    )
    result = validator.validate()
    assert result["valid"], result["errors"]
    assert any("undocumented" in w.lower() or "decision index" in w.lower() for w in result["warnings"])


def test_documented_governance_commit_subject_suppresses_warning(tmp_path, monkeypatch):
    doc = VALID_DOC.replace(
        "- 2026-01-01 Old entry → [record](plans/old.md)",
        "- 2026-06-25 Latest entry → [record](plans/latest.md)",
    )
    validator = _write(tmp_path, doc)

    def fake_commits(self, after):
        return [("def5678", "feat(governance): panel consensus update", "2026-06-26")]

    monkeypatch.setattr(
        ProjectKnowledgeValidator,
        "_git_governance_commits_after",
        fake_commits,
    )
    result = validator.validate()
    assert not any("Governance-surface commit" in w for w in result["warnings"])


def test_governance_surface_paths_exist_and_cover_verification_surfaces():
    required = {
        "VERIFY.md",
        "acceptance.yaml",
        "features",
        "reflective-prompt-library/plans/route-004-independent-holdout-eval.yaml",
        "reflective-prompt-library/plans/route-005-paired-holdout-eval.yaml",
        "reflective-prompt-library/plans/validate_links.py",
        "reflective-prompt-library/plans/validate_record_hygiene.py",
        "reflective-prompt-library/plans/validate_benchmark_fixture.py",
        "reflective-prompt-library/plans/validate_route_fixture.py",
        "reflective-prompt-library/plans/verify_installed_skills.py",
    }
    assert required <= set(GOVERNANCE_SURFACE_PATHS)
    for rel in GOVERNANCE_SURFACE_PATHS:
        assert (REPO_ROOT / rel).exists(), f"missing governance surface path: {rel}"
