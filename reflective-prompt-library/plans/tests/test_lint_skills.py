"""Pytest mirrors for lint_skills.py (Round 77 anti-drift)."""

import shutil
import subprocess
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from lint_skills import SkillLinter  # noqa: E402
from validate_skill_examples import CORE_SKILLS  # noqa: E402

REPO_ROOT = Path(__file__).parent.parent.parent.parent
LINT_SCRIPT = Path(__file__).parent.parent / "lint_skills.py"


@pytest.fixture(scope="module")
def lint_results():
    return SkillLinter(str(REPO_ROOT)).lint_all()


def test_live_repo_has_no_lint_errors(lint_results):
    assert lint_results["total_errors"] == 0, [
        (item["file"], item["errors"])
        for item in lint_results["file_results"]
        if item["errors"]
    ]


def test_all_nine_core_skills_are_linted_as_skills(lint_results):
    skill_files = {
        item["file"]
        for item in lint_results["file_results"]
        if item["type"] == "skill" and item["file"].endswith("SKILL.md")
    }
    for skill in CORE_SKILLS:
        expected = f"reflective-prompt-library/skills/{skill}/SKILL.md"
        assert expected in skill_files, skill

def test_composable_category_file_is_linted_as_prompt(lint_results):
    by_file = {item["file"]: item for item in lint_results["file_results"]}
    assert by_file["reflective-prompt-library/00-core/core-short.md"]["type"] == "prompt"


def test_docs_and_plans_are_classified_as_documents(lint_results):
    by_file = {item["file"]: item for item in lint_results["file_results"]}
    for path in (
        "reflective-prompt-library/PROJECT_KNOWLEDGE.md",
        "reflective-prompt-library/plans/dormant-work-specs-2026-07-11.md",
        "reflective-prompt-library/plans/proposals/acceptance-join-validator-proposal.md",
        "reflective-prompt-library/plans/proposals/arm-blinded-eval-harness-proposal.md",
        "reflective-prompt-library/plans/proposals/golden-benchmark-runner-proposal.md",
        "reflective-prompt-library/plans/proposals/headless-agent-cli-contract-proposal.md",
        "reflective-prompt-library/plans/proposals/router-trace-linter-proposal.md",
        "review/final-report.md",
    ):
        result = by_file[path]
        assert result["type"] == "document"
        assert result["warnings"] == []


def test_long_document_skips_prompt_and_skill_heuristics(tmp_path):
    path = tmp_path / "reflective-prompt-library" / "plans" / "long-record.md"
    path.parent.mkdir(parents=True)
    path.write_text(("# Record\nproduction auth evidence\n" * 300), encoding="utf-8")
    result = SkillLinter(str(tmp_path)).lint_file(path)
    assert result == {
        "file": "reflective-prompt-library/plans/long-record.md",
        "type": "document",
        "errors": [],
        "warnings": [],
        "suggestions": [],
    }


def test_long_composable_prompt_has_type_correct_warning(tmp_path):
    path = tmp_path / "reflective-prompt-library" / "00-core" / "long-prompt.md"
    path.parent.mkdir(parents=True)
    path.write_text("# Purpose\n" + ("instruction\n" * 501), encoding="utf-8")
    result = SkillLinter(str(tmp_path)).lint_file(path)
    assert result["type"] == "prompt"
    assert any(warning.startswith("Prompt body is very long") for warning in result["warnings"])
    assert not any(warning.startswith("Skill body") for warning in result["warnings"])


def test_skill_missing_description_reports_error(tmp_path):
    skill_dir = tmp_path / "reflective-prompt-library" / "skills" / "reflective-brief"
    skill_dir.mkdir(parents=True)
    skill_file = skill_dir / "SKILL.md"
    skill_file.write_text(
        """---
name: reflective-brief
license: MIT
---
# Brief
""",
        encoding="utf-8",
    )
    result = SkillLinter(str(tmp_path)).lint_file(skill_file)
    assert result["type"] == "skill"
    assert any("description" in err.lower() for err in result["errors"])


def _write_broken_skill_repo(root: Path) -> None:
    """Minimal temp repo tree that lint_skills.main() resolves via __file__."""
    plans_dir = root / "reflective-prompt-library" / "plans"
    skill_dir = root / "reflective-prompt-library" / "skills" / "broken-skill"
    plans_dir.mkdir(parents=True)
    skill_dir.mkdir(parents=True)
    shutil.copy(LINT_SCRIPT, plans_dir / "lint_skills.py")
    shutil.copy(LINT_SCRIPT.with_name("markdown_scan.py"), plans_dir)
    (skill_dir / "SKILL.md").write_text(
        """---
name: broken-skill
license: MIT
---
# Broken
""",
        encoding="utf-8",
    )


def test_lint_skills_cli_exits_nonzero_on_errors(tmp_path):
    """CLI must fail when lint errors exist (validate_links-style exit behavior)."""
    _write_broken_skill_repo(tmp_path)
    script = tmp_path / "reflective-prompt-library" / "plans" / "lint_skills.py"

    completed = subprocess.run(
        [sys.executable, str(script)],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=False,
    )
    output = completed.stdout + completed.stderr

    assert completed.returncode != 0, output
    assert "Linting failed" in output
    assert "description" in output.lower()


def test_lint_all_skips_hidden_venv_and_cache_directories(tmp_path):
    (tmp_path / "ok.md").write_text("# OK\n", encoding="utf-8")
    for hidden in (".venv", ".pytest_cache"):
        d = tmp_path / hidden / "pkg" / "bad-skill"
        d.mkdir(parents=True)
        (d / "SKILL.md").write_text("# Bad\n", encoding="utf-8")
    results = SkillLinter(str(tmp_path)).lint_all()
    assert results["total_files"] == 1
    assert results["total_errors"] == 0


def test_lint_file_checks_dangerous_patterns_in_skill_support_docs(tmp_path):
    tpl = tmp_path / "reflective-prompt-library" / "skills" / "flow-control-generator" / "TEMPLATES.md"
    tpl.parent.mkdir(parents=True)
    tpl.write_text("# Templates\n```bash\nrm -rf /tmp/demo\n```\n", encoding="utf-8")
    result = SkillLinter(str(tmp_path)).lint_file(tpl)
    assert result["type"] == "document"
    assert any("dangerous pattern" in w.lower() for w in result["warnings"])


def test_lint_file_missing_relative_path_handles_error_without_value_error(tmp_path):
    missing = Path("does-not-exist-outside-root.md")
    result = SkillLinter(str(tmp_path)).lint_file(missing)
    assert result["type"] == "error"
    assert result["errors"]
