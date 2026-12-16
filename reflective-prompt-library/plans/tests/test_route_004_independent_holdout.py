"""Independent holdout guards for ROUTE-004 and the paired ROUTE-005.

ROUTE-004 was authored by an agent that saw only the nine core skill descriptions and labeled
blind by a second agent. It is a measurement, not a tuning set, so these guards check:
- the fixture keeps one balanced group per core workflow;
- held-out accuracy never falls below the baseline measured before any tuning (35/63);
- no ROUTE-004 phrase has leaked into a routed surface, the router or another fixture —
  a leaked phrase is no longer held out.
"""

import re
import sys
from pathlib import Path

import pytest

PLANS = Path(__file__).resolve().parent.parent
LIBRARY = PLANS.parent
sys.path.insert(0, str(PLANS))

import route_paraphrase_eval  # noqa: E402
from route_paraphrase_eval import ParaphraseEval, load_route_eval_config  # noqa: E402
from validate_route_fixture import VALID_WORKFLOWS  # noqa: E402

ROUTE_004 = PLANS / "route-004-independent-holdout-eval.yaml"
ROUTE_005 = PLANS / "route-005-paired-holdout-eval.yaml"
BASELINE_MATCHES, BASELINE_TOTAL = 35, 63
BASELINE_MAX_SILENT_DOWNGRADES = 10
CJK = re.compile(r"[\u4e00-\u9fff]")


def _groups(fixture=ROUTE_004):
    return load_route_eval_config(fixture)["holdout_sets"]


def _phrases(fixture=ROUTE_004):
    return [p for g in _groups(fixture) for p in g["phrases"]]


def test_route_004_has_one_balanced_group_per_core_workflow():
    groups = _groups()
    assert sorted(g["expected_workflow"] for g in groups) == sorted(VALID_WORKFLOWS)
    for group in groups:
        assert len(group["phrases"]) == 7, group["name"]
        assert sum(bool(CJK.search(p)) for p in group["phrases"]) >= 3, group["name"]
    assert len(set(_phrases())) == BASELINE_TOTAL


def test_route_004_accuracy_never_drops_below_pre_tuning_baseline():
    results = ParaphraseEval(str(LIBRARY.parent), ROUTE_004).run_eval()
    summary = results["summary"]
    assert summary["total_paraphrases"] == BASELINE_TOTAL
    assert summary["consistency_rate"] >= BASELINE_MATCHES / BASELINE_TOTAL
    assert len(summary["silent_downgrade_incidents"]) <= BASELINE_MAX_SILENT_DOWNGRADES


def test_route_004_cli_failure_reports_silent_downgrades_not_consistency(tmp_path, monkeypatch, capsys):
    plans = tmp_path / "reflective-prompt-library" / "plans"
    plans.mkdir(parents=True)
    fixture = plans / ROUTE_004.name
    fixture.write_bytes(ROUTE_004.read_bytes())
    monkeypatch.setattr(route_paraphrase_eval, "__file__", str(plans / "route_paraphrase_eval.py"))
    monkeypatch.setattr(sys, "argv", ["route_paraphrase_eval.py", str(fixture)])
    rc = route_paraphrase_eval.main()
    out = capsys.readouterr().out
    assert rc == 1
    assert "silent downgrade incident(s)" in out
    assert "consistency <" not in out


def test_route_005_keeps_two_balanced_sets_and_direction_of_language_comparison():
    config = load_route_eval_config(ROUTE_005)
    assert config["paired_languages"] == ["en", "zh-TW"]
    groups = config["holdout_sets"]
    assert len({g["name"] for g in groups}) == len(groups) == 18
    for prefix in ("desk_", "field_"):
        labels = [g["expected_workflow"] for g in groups if g["name"].startswith(prefix)]
        assert sorted(labels) == sorted(VALID_WORKFLOWS)
    for group in groups:
        en, tw = group["phrases"]
        assert not CJK.search(en) and CJK.search(tw), group["name"]
    assert len(set(_phrases(ROUTE_005))) == 36


@pytest.mark.parametrize("held", [ROUTE_004, ROUTE_005], ids=["independent", "paired"])
def test_independent_phrases_stay_out_of_routed_surfaces_router_and_other_fixtures(held):
    surfaces = {
        "SKILL_TRIGGER_CHEATSHEET.md": LIBRARY / "skills" / "SKILL_TRIGGER_CHEATSHEET.md",
        "SKILL_TRIGGER_CHEATSHEET.zh-TW.md": LIBRARY / "skills" / "SKILL_TRIGGER_CHEATSHEET.zh-TW.md",
        "route_paraphrase_eval.py": PLANS / "route_paraphrase_eval.py",
        "route-001": PLANS / "route-001-paraphrase-eval.yaml",
        "route-002": PLANS / "route-002-holdout-eval.yaml",
        "route-003": PLANS / "route-003-adversarial-eval.yaml",
    }
    other = ROUTE_005 if held == ROUTE_004 else ROUTE_004
    surfaces[other.name] = other
    for skill in sorted((LIBRARY / "skills").glob("*/SKILL.md")):
        surfaces[str(skill.relative_to(LIBRARY))] = skill
    texts = {name: path.read_text(encoding="utf-8").lower() for name, path in surfaces.items()}
    leaks = [(phrase, name) for phrase in _phrases(held) for name, text in texts.items() if phrase.lower() in text]
    assert leaks == []
