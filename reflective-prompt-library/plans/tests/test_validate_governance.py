"""Pytest mirrors for validate_governance.py (Round 77 anti-drift)."""

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent.parent))

from validate_governance import CANONICAL_CONTEXT_LOAD, GovernanceValidator  # noqa: E402
from validate_skill_examples import CORE_SKILLS, DOMAIN_PACK_SKILLS  # noqa: E402

REPO_ROOT = Path(__file__).parent.parent.parent.parent


@pytest.fixture(scope="module")
def governance_results():
    return GovernanceValidator(str(REPO_ROOT)).validate_all()


def test_canonical_context_load_matches_core_skills():
    assert set(CANONICAL_CONTEXT_LOAD) == set(CORE_SKILLS)
    assert len(CANONICAL_CONTEXT_LOAD) == 9


def test_all_skills_pass_governance_validation(governance_results):
    assert governance_results["total_skills"] == len(CORE_SKILLS) + len(DOMAIN_PACK_SKILLS)
    assert len(CORE_SKILLS) == 9
    assert governance_results["invalid_skills"] == 0, governance_results["errors"]


def test_unregistered_skill_directory_fails_validation(tmp_path):
    """Option B guard: a SKILL.md outside CORE+DOMAIN_PACK registries is an error."""
    skills_dir = tmp_path / "reflective-prompt-library" / "skills" / "rogue-skill"
    skills_dir.mkdir(parents=True)
    skills_dir.joinpath("SKILL.md").write_text(
        """---
name: rogue-skill
description: test
risk_level: low
human_review_required: false
external_io: false
context_load: low
---
# Test
""",
        encoding="utf-8",
    )
    results = GovernanceValidator(str(tmp_path)).validate_all()
    assert any(
        "Unregistered skill directory" in err
        for item in results["errors"]
        for err in item["errors"]
    )


@pytest.mark.parametrize("skill,expected_load", sorted(CANONICAL_CONTEXT_LOAD.items()))
def test_live_skill_context_load_matches_panel_table(skill, expected_load):
    skill_path = (
        REPO_ROOT / "reflective-prompt-library" / "skills" / skill / "SKILL.md"
    )
    validator = GovernanceValidator(str(REPO_ROOT))
    frontmatter = validator.extract_frontmatter(skill_path.read_text(encoding="utf-8"))
    assert frontmatter.get("context_load", "").lower() == expected_load


def test_wrong_context_load_fails_validation(tmp_path):
    skills_dir = tmp_path / "reflective-prompt-library" / "skills" / "reflective-dispatch"
    skills_dir.mkdir(parents=True)
    skills_dir.joinpath("SKILL.md").write_text(
        """---
name: reflective-dispatch
description: test
risk_level: low
human_review_required: false
external_io: false
context_load: high
---
# Test
""",
        encoding="utf-8",
    )
    results = GovernanceValidator(str(tmp_path)).validate_all()
    assert results["invalid_skills"] == 1
    assert any(
        "context_load must be 'low'" in err
        for item in results["errors"]
        for err in item["errors"]
    )


def test_missing_governance_field_fails_validation(tmp_path):
    skills_dir = tmp_path / "reflective-prompt-library" / "skills" / "reflective-brief"
    skills_dir.mkdir(parents=True)
    skills_dir.joinpath("SKILL.md").write_text(
        """---
name: reflective-brief
description: test
---
# Test
""",
        encoding="utf-8",
    )
    results = GovernanceValidator(str(tmp_path)).validate_all()
    assert results["invalid_skills"] == 1
    assert any(
        "Missing required field" in err
        for item in results["errors"]
        for err in item["errors"]
    )


def test_domain_pack_missing_self_label_fails_validation(tmp_path):
    skills_dir = (
        tmp_path
        / "reflective-prompt-library"
        / "skills"
        / "flow-control-generator"
    )
    skills_dir.mkdir(parents=True)
    skills_dir.joinpath("SKILL.md").write_text(
        """---
name: flow-control-generator
description: test
license: MIT
risk_level: medium
human_review_required: false
external_io: false
context_load: medium
---
# Test
""",
        encoding="utf-8",
    )
    results = GovernanceValidator(str(tmp_path)).validate_all()
    assert results["invalid_skills"] == 1
    assert any(
        "Domain-pack skill must self-label" in err
        for item in results["errors"]
        for err in item["errors"]
    )


def test_domain_packs_are_absent_from_dispatch_route_table():
    dispatch = (
        REPO_ROOT
        / "reflective-prompt-library"
        / "skills"
        / "reflective-dispatch"
        / "SKILL.md"
    ).read_text(encoding="utf-8")
    route = dispatch.split("## Route", 1)[1].split("## Strictness Ladder", 1)[0]
    for pack in DOMAIN_PACK_SKILLS:
        assert pack not in route, f"{pack} must remain outside core dispatch routes"


def test_reflective_risk_human_review_flag_is_pinned():
    """reflective-risk is the human-review gate; flipping its flag to false must
    fail here — the readme test derives the required set dynamically, so a flip
    would otherwise pass `make all` silently (found 2026-09-23 review)."""
    meta = (
        REPO_ROOT
        / "reflective-prompt-library"
        / "skills"
        / "reflective-risk"
        / "SKILL.md"
    ).read_text(encoding="utf-8").split("---", 2)[1]
    assert "human_review_required: true" in meta


def test_governance_rejects_fields_under_non_metadata_nested_mapping(tmp_path):
    skills_dir = tmp_path / "reflective-prompt-library" / "skills" / "reflective-brief"
    skills_dir.mkdir(parents=True)
    skills_dir.joinpath("SKILL.md").write_text(
        """---
name: reflective-brief
description: test
license: MIT
extra:
  risk_level: low
  human_review_required: false
  external_io: false
  context_load: low
---
# Test
""",
        encoding="utf-8",
    )
    results = GovernanceValidator(str(tmp_path)).validate_all()
    assert results["invalid_skills"] == 1
    assert any(
        "Missing required field" in err
        for item in results["errors"]
        for err in item["errors"]
    )


def test_governance_ignores_triple_dashes_inside_quoted_description(tmp_path):
    skills_dir = tmp_path / "reflective-prompt-library" / "skills" / "reflective-brief"
    skills_dir.mkdir(parents=True)
    skills_dir.joinpath("SKILL.md").write_text(
        """---
name: reflective-brief
description: "checks --- separator"
license: MIT
metadata:
  risk_level: low
  human_review_required: false
  external_io: false
  context_load: low
---
# Test
""",
        encoding="utf-8",
    )
    results = GovernanceValidator(str(tmp_path)).validate_all()
    assert results["invalid_skills"] == 0, results["errors"]


def test_governance_does_not_coerce_yaml_boolean_aliases(tmp_path):
    skill_file = tmp_path / "reflective-prompt-library" / "skills" / "reflective-brief" / "SKILL.md"
    skill_file.parent.mkdir(parents=True)
    skill_file.write_text(
        "---\nname: reflective-brief\ndescription: test\nlicense: MIT\n"
        "metadata:\n  risk_level: low\n  human_review_required: off\n"
        "  external_io: false\n  context_load: low\n---\n# Test\n",
        encoding="utf-8",
    )
    results = GovernanceValidator(str(tmp_path)).validate_all()
    assert results["invalid_skills"] == 1
    assert any(
        "Invalid value for human_review_required: off" in err
        for item in results["errors"]
        for err in item["errors"]
    )
