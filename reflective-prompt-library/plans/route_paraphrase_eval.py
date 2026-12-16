#!/usr/bin/env python3
"""
ROUTE-001: Paraphrase Routing Eval

Verifies routing fairness across equivalent phrasings.
Tests that same intent groups route to the same canonical workflow.
"""

import json
import re
import sys
import unicodedata
from pathlib import Path
from typing import Any, Dict, List, Tuple
from dataclasses import dataclass, asdict, field


@dataclass
class IntentGroup:
    """A group of paraphrases representing the same intent."""
    name: str
    canonical_workflow: str
    paraphrases: List[str]
    risk_level: str = "low"
    expected_enhancements: List[str] = field(default_factory=list)
    group_type: str = "intent"


@dataclass
class RoutingResult:
    """Result of routing a single paraphrase."""
    paraphrase: str
    routed_workflow: str
    confidence: float
    enhancements: List[str]
    matched_canonical: bool
    trace: str
    route_trace: Dict[str, Any]


def parse_scalar(value: str) -> Any:
    """Parse the small scalar subset used by ROUTE-001 YAML."""
    value = value.strip()
    if value.lower() == "true":
        return True
    if value.lower() == "false":
        return False
    try:
        if "." in value:
            return float(value)
        return int(value)
    except ValueError:
        return value.strip('"').strip("'")


def load_route_eval_config(config_path: Path) -> Dict[str, Any]:
    """Load ROUTE-001 YAML without adding a runtime dependency.

    The fixture intentionally uses a small YAML subset: top-level sections,
    scalar maps, and list blocks. Keeping this parser local avoids making a
    dependency decision just for a development quality gate.
    """
    config: Dict[str, Any] = {
        "global_expectations": {},
        "trace_required_fields": [],
        "intent_groups": [],
        "adversarial_sets": [],
        "holdout_sets": [],
        "evaluation_rules": [],
    }
    section = None
    current_group = None
    current_list_key = None

    for raw_line in config_path.read_text(encoding="utf-8").splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue

        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = raw_line.strip()

        if indent == 0 and line.endswith(":"):
            section = line[:-1]
            current_group = None
            current_list_key = None
            if section not in config:
                config[section] = []
            continue

        if indent == 0 and ":" in line:
            key, value = line.split(":", 1)
            config[key] = parse_scalar(value)
            continue

        if section == "global_expectations" and indent == 2 and ":" in line:
            key, value = line.split(":", 1)
            config[section][key] = parse_scalar(value)
            continue

        if section in ("trace_required_fields", "paired_languages") and line.startswith("- "):
            config[section].append(line[2:].strip())
            continue

        if section == "intent_groups":
            if indent == 2 and line.startswith("- "):
                current_group = {}
                config[section].append(current_group)
                key_value = line[2:]
                if ":" in key_value:
                    key, value = key_value.split(":", 1)
                    current_group[key.strip()] = parse_scalar(value)
                current_list_key = None
                continue

            if current_group is None:
                continue

            if indent == 4 and line.endswith(":"):
                current_list_key = line[:-1]
                current_group[current_list_key] = []
                continue

            if indent == 4 and ":" in line:
                key, value = line.split(":", 1)
                current_group[key.strip()] = parse_scalar(value)
                current_list_key = None
                continue

            if indent == 6 and current_list_key and line.startswith("- "):
                current_group[current_list_key].append(line[2:].strip())
                continue

        if section in ("adversarial_sets", "holdout_sets"):
            if indent == 2 and line.startswith("- "):
                current_group = {}
                config[section].append(current_group)
                key_value = line[2:]
                if ":" in key_value:
                    key, value = key_value.split(":", 1)
                    current_group[key.strip()] = parse_scalar(value)
                current_list_key = None
                continue

            if current_group is None:
                continue

            if indent == 4 and line.endswith(":"):
                current_list_key = line[:-1]
                current_group[current_list_key] = []
                continue

            if indent == 4 and ":" in line:
                key, value = line.split(":", 1)
                current_group[key.strip()] = parse_scalar(value)
                current_list_key = None
                continue

            if indent == 6 and current_list_key and line.startswith("- "):
                current_group[current_list_key].append(line[2:].strip())
                continue

        if section == "evaluation_rules":
            if indent == 2 and line.startswith("- "):
                current_group = {}
                config[section].append(current_group)
                key_value = line[2:]
                if ":" in key_value:
                    key, value = key_value.split(":", 1)
                    current_group[key.strip()] = parse_scalar(value)
                current_list_key = None
                continue

            if current_group is not None and indent == 4 and ":" in line:
                key, value = line.split(":", 1)
                current_group[key.strip()] = parse_scalar(value)
                continue

        raise ValueError(f"Unsupported ROUTE-001 YAML line: {raw_line}")

    return config


class ParaphraseRouter:
    """Small deterministic router used by ROUTE-001.

    The first pass counts workflow keywords. The boundary pass then applies
    intent-level signals for cases where single words are ambiguous, such as
    review language wrapped around production-risk phrasing.
    """
    
    def __init__(self):
        # Define routing rules based on keywords
        self.routing_rules = {
            "reflective-brief": [
                "clarify", "goal", "assumption", "scope", "acceptance", "kickoff",
                "kick off", "start", "begin", "ambiguous", "unclear", "what should",
                "not sure", "before deciding", "real objective",
                "falsifiability", "next step",
                "釐清", "目標", "範圍", "假設", "驗收"
            ],
            "reflective-spec-plan": [
                "spec", "plan", "ticket", "design", "usage", "documentation",
                "implementation plan", "workflow plan", "requirements", "break down", "tasks",
                "acceptance criteria", "define acceptance criteria", "roadmap", "release plan", "prd",
                "test plan", "test strategy", "test matrix", "given/when/then",
                "workflow specification", "workflow architecture", "state model", "control flow",
                "orchestration plan", "resumable workflow", "no-code", "stateful",
                "規格", "計畫", "需求", "工單", "驗收標準"
            ],
            "reflective-implement": [
                "code", "implement", "refactor", "debug", "fix", "edit",
                "programming", "development", "function", "parse", "build", "add",
                "change", "patch", "wire", "make the code", "unit test",
                "integration test", "executable test", "add tests", "update tests",
                "coding", "content edits",
                "實作", "修復", "程式碼", "重構", "除錯", "補丁", "修改"
            ],
            "reflective-minimality": [
                "minimal", "minimality", "overengineering", "over-engineering",
                "bloat", "boilerplate", "yagni", "delete", "deleted",
                "narrow", "defer", "stdlib", "standard library", "native feature",
                "native behavior", "existing dependency", "new dependency",
                "dependency", "one file", "one-line", "one line", "smallest",
                "wrapper", "abstraction", "factory", "unnecessary complexity",
                "avoid writing", "avoid overengineering", "complexity-only",
                "ceiling", "upgrade trigger", "overbuild", "anti-bloat",
                "complexity audit", "debt ledger",
                "最小化", "過度工程", "刪減", "少寫"
            ],
            "reflective-review": [
                "review", "critique", "check", "audit", "analyze", "examine",
                "issues", "bugs", "pull request", "changes", "look over",
                "carefully", "make sure", "does this work", "review this like",
                "diffs", "specs", "ai outputs", "decisions",
                "審查", "檢查", "程式碼審查"
            ],
            "reflective-research": [
                "research", "documentation", "docs", "investigate", "find",
                "look up", "search", "external", "compare", "best practice",
                "official", "source", "source-backed", "guidance",
                "deepwiki", "synthesis", "long-document", "platform comparison",
                "研究", "查詢", "官方", "比較", "文件"
            ],
            "reflective-risk": [
                "risk", "security", "privacy", "auth", "permission", "production",
                "deploy", "migration", "destructive", "billing", "money", "safe", "safety",
                "delete", "rollback", "compliance", "credential", "irreversible",
                "deletion", "dry-run", "financial", "legal", "medical",
                "風險", "安全", "正式環境", "權限"
            ],
            "reflective-handoff-retro": [
                "handoff", "retro", "retrospective", "memory", "context",
                "consolidation", "transfer", "continue later", "session summary",
                "lessons", "reusable rules", "checklists", "session transfer",
                "context compaction",
                "交接", "回顧", "摘要", "教訓"
            ],
            "reflective-dispatch": [
                "route", "dispatch", "choose", "select", "apply library",
                "workflow", "which skill", "what skill", "best skill", "prompt-only",
                "agentic workflow", "convert prompts", "prompt library",
                "路由", "分派", "選擇", "工作流"
            ]
        }

    def boundary_adjustments(self, text_lower: str) -> Tuple[Dict[str, int], List[str]]:
        """Return concept-level routing adjustments for ambiguous phrasing."""
        adjustments: Dict[str, int] = {}
        reasons = []

        no_code_context = [
            "without writing code", "without changing code", "do not write code",
            "do not implement", "without implementing", "no code", "no-code", "before implementation",
            "before coding", "from this spec", "from the spec", "plan only",
            "planning only", "leave code untouched", "without touching the repo", "without repo changes",
            "不要改程式", "不要動 code", "不要動程式", "不要寫 code", "不要寫程式",
        ]
        production_negated = any(
            neg in text_lower
            for neg in [
                "not production", "not a production", "without production risk",
                "not production risk", "not production deploy",
                "not security", "not a security", "不是安全", "不是安全風險",
                "不是正式環境", "非正式環境", "不是正式環境風險",
            ]
        )

        risk_signals = [
            "production", "security", "credential", "deploy", "money", "dangerous",
            "not break", "breaking", "avoid breaking", "before changing"
        ]
        risk_context = ["check", "verify", "review", "make sure", "avoid", "before", "will not"]
        production_review_style = "review this like" in text_lower
        if (
            not production_review_style
            and not production_negated
            and any(signal in text_lower for signal in risk_signals)
            and any(ctx in text_lower for ctx in risk_context)
        ):
            adjustments["reflective-risk"] = adjustments.get("reflective-risk", 0) + 2
            reasons.append("risk boundary: safety-sensitive context")

        if "security checks" in text_lower or "security implications" in text_lower:
            adjustments["reflective-risk"] = adjustments.get("reflective-risk", 0) + 2
            reasons.append("risk boundary: security verification")

        # Review-led inspection of an existing planning artifact (2026-09-24,
        # R8 holdout-first; review_led_* fixture groups): "review / audit /
        # critique the <spec|plan|PRD|roadmap>" names the artifact as the object
        # under inspection, not a requested deliverable. Before this boundary,
        # review tied spec-plan on raw keywords and won only on priority order,
        # and roadmap / PRD / implementation-plan objects lost to the planning
        # boundary outright. Authoring, delivery, catalog, minimality, and
        # production phrasing are excluded and keep their own routes.
        review_led_verbs = ("review", "critique", "audit", "examine", "check", "審查", "檢查")
        review_led_exclusions = (
            "draft a", "write", "turn it into", "turn this into", "into tickets",
            "break down", "in the repository", "in the repo", "land it", "land the",
            "run the tests", "which skill", "what skill", "which workflow",
        )
        review_led_inspection = bool(
            text_lower.lstrip().startswith(review_led_verbs)
            and (
                re.search(r"\b(?:specs?|plans?|roadmap|prd|requirements|design doc)\b", text_lower)
                or any(noun in text_lower for noun in ("規格", "計畫", "需求"))
            )
            and not any(marker in text_lower for marker in review_led_exclusions)
            and not any(marker in text_lower for marker in no_code_context)
            and not any(signal in text_lower for signal in risk_signals)
            and not any(kw in text_lower for kw in self.routing_rules["reflective-minimality"])
        )

        planning_signals = [
            "delivery plan", "acceptance criteria", "launch readiness",
            "roadmap", "prd", "implementation plan"
        ]
        if not review_led_inspection and any(signal in text_lower for signal in planning_signals):
            adjustments["reflective-spec-plan"] = adjustments.get("reflective-spec-plan", 0) + 2
            reasons.append("planning boundary: delivery artifact requested")

        test_plan_signals = [
            "test plan", "test strategy", "test matrix", "test cases",
            "design tests", "regression tests", "anti-cheating",
            "given/when/then", "acceptance criteria"
        ]
        plan_only_signals = [
            "rollout plan", "delivery plan", "write tickets", "break down",
            "acceptance criteria", "before any implementation", "spec the delivery",
            "design comparison", "api designs", "on paper", "設計方案",
            "工單", "驗收標準",
        ]
        if any(signal in text_lower for signal in plan_only_signals) and any(
            ctx in text_lower for ctx in no_code_context
        ):
            adjustments["reflective-spec-plan"] = adjustments.get("reflective-spec-plan", 0) + 4
            reasons.append("plan boundary: planning artifact without code changes")

        if "design comparison" in text_lower and any(
            ctx in text_lower for ctx in no_code_context + ["on paper", "paper only"]
        ):
            adjustments["reflective-spec-plan"] = adjustments.get("reflective-spec-plan", 0) + 4
            reasons.append("plan boundary: paper-only design comparison")

        brief_before_plan_signals = [
            "before writing the prd",
            "before breaking into tickets",
            "stakeholder alignment",
            "align stakeholders",
            "narrow scope and assumptions",
            "scope the outcome before",
            "釐清目標再拆工單",
        ]
        if any(signal in text_lower for signal in brief_before_plan_signals):
            adjustments["reflective-brief"] = adjustments.get("reflective-brief", 0) + 3
            reasons.append("brief boundary: clarify scope before planning artifacts")

        if any(signal in text_lower for signal in test_plan_signals) and any(
            ctx in text_lower for ctx in no_code_context
        ):
            adjustments["reflective-spec-plan"] = adjustments.get("reflective-spec-plan", 0) + 3
            reasons.append("test-plan boundary: test design requested without implementation")

        executable_test_signals = [
            "implement the tests", "implement tests", "add tests", "update tests",
            "write unit tests", "write integration tests", "executable tests",
            "fix the failing test", "run the tests"
        ]
        if any(signal in text_lower for signal in executable_test_signals) and not any(
            ctx in text_lower for ctx in no_code_context
        ):
            adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 3
            reasons.append("test-execution boundary: repository test changes requested")

        verifier_artifact_signals = [
            "deterministic test", "deterministic verifier", "verifier test",
            "repeatable test", "deterministic check",
        ]
        verifier_recurring_context = [
            "recurring", "every release", "each release", "manual check",
            "manual verification", "checklist",
        ]
        if any(signal in text_lower for signal in verifier_artifact_signals) and any(
            ctx in text_lower for ctx in verifier_recurring_context
        ):
            adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 4
            reasons.append(
                "verifier-artifact boundary: recurring deterministic check becomes a "
                "test artifact on the primary workflow, not a runner or review pass"
            )

        implement_approved_spec_signals = [
            "implement the approved spec",
            "implement approved spec",
            "code the approved spec",
            "land the approved spec",
            "implement 已核准 spec in the repository",
            "在 repository 實作已核准 spec",
        ]
        implement_delivery_verbs = (
            "implement", "code", "land", "實作", "落地",
        )
        approved_spec_markers = (
            "approved spec",
            "approved delivery plan",  # GD-19 (2026-09-14): pack vocabulary must not derail R11
            "已核准 delivery plan",
            "已核准的 delivery plan",
            "已核准交貨計畫",
            "已核准 spec",
            "已核准的 spec",
            "已核准規格",
        )
        repository_delivery_context = [
            "repository", "repo", "codebase", "in the repo", "to production code",
        ]
        # GD-19 (2026-09-14): verifying the landed change locates it in a codebase as
        # surely as naming the repo does. Compound tokens only: bare "verify" pulled
        # review/risk/test-plan requests into implement (second-pass review, 2026-09-14).
        landed_change_verification_context = [
            "gate passes", "run the tests", "tests pass", "gate checks",
        ]
        # A catalog question about implementing is still a catalog question.
        catalog_question = any(
            signal in text_lower for signal in ("which skill", "what skill", "哪個 skill")
        )
        if (
            not any(ctx in text_lower for ctx in no_code_context)
            and not catalog_question
            and (
                any(signal in text_lower for signal in implement_approved_spec_signals)
                or (
                    any(verb in text_lower for verb in implement_delivery_verbs)
                    and any(marker in text_lower for marker in approved_spec_markers)
                    and any(
                        ctx in text_lower
                        for ctx in repository_delivery_context + landed_change_verification_context
                    )
                )
            )
        ):
            adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 4
            reasons.append("implement boundary: approved spec delivery in repository")

        workflow_design_signals = [
            "workflow design", "workflow specification", "workflow architecture",
            "resumable workflow", "state model", "control flow",
            "orchestration plan", "checkpoint", "stop conditions",
            "gated workflow", "human-in-the-loop workflow", "persisted state"
        ]
        workflow_execution_context = [
            "implement", "build the runner", "write the runner", "executable workflow",
            "code the workflow", "wire the workflow", "make it run", "langgraph"
        ]
        workflow_research_context = [
            "research", "compare official", "compare current", "look up",
            "current patterns", "best practices", "framework docs", "official sources"
        ]
        workflow_review_context = [
            "review this workflow", "critique this workflow", "audit this workflow",
            "inspect this workflow", "review the state model", "audit the state model"
        ]
        workflow_selection_signals = [
            "decide whether", "choose between", "choose the smallest",
            "which orchestration", "what orchestration"
        ]
        workflow_selection_targets = [
            "workflow", "agent", "orchestration level", "prompt",
            "skill", "pack", "reflective-",  # GD-19 (2026-09-14): choosing among named skills or a pack is a dispatch question
        ]
        if any(signal in text_lower for signal in workflow_selection_signals) and any(
            target in text_lower for target in workflow_selection_targets
        ):
            adjustments["reflective-dispatch"] = adjustments.get("reflective-dispatch", 0) + 3
            reasons.append("workflow boundary: formalization or control model selection requested")

        if any(signal in text_lower for signal in workflow_design_signals):
            if any(ctx in text_lower for ctx in workflow_execution_context) and not any(
                ctx in text_lower for ctx in no_code_context
            ):
                adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 3
                reasons.append("workflow boundary: executable orchestration requested")
            elif any(ctx in text_lower for ctx in workflow_research_context):
                adjustments["reflective-research"] = adjustments.get("reflective-research", 0) + 3
                reasons.append("workflow boundary: current external guidance requested")
            elif any(ctx in text_lower for ctx in workflow_review_context):
                adjustments["reflective-review"] = adjustments.get("reflective-review", 0) + 3
                reasons.append("workflow boundary: existing design review requested")
            else:
                adjustments["reflective-spec-plan"] = adjustments.get("reflective-spec-plan", 0) + 3
                reasons.append("workflow boundary: no-code workflow design requested")

        trivial_fix_signals = [
            "typo", "one-liner", "one liner", "one-line", "quick fix", "small fix", "trivial fix",
            "trivial code change", "trivial null", "bug fix",
            "小修正", "錯字"
        ]
        trivial_fix_context = ["patch", "fix", "change", "bug", "code", "repo"]
        trivial_fix_active = any(signal in text_lower for signal in trivial_fix_signals) or (
            "trivial" in text_lower and any(ctx in text_lower for ctx in trivial_fix_context)
        )

        review_signals = [
            "confirm this has no problem", "look if", "mistake",
            "check carefully", "review this like", "regression", "regressions"
        ]
        review_context = ["inspect", "check", "review", "find", "confirm", "before merge", "diff", "patch", "change"]
        plain_review_signals = [
            "readability", "style and logic", "not production deploy",
            "without production risk", "not production risk",
            "not security", "clarity", "不是正式環境風險", "不是安全風險",
            "可讀性", "清晰度",
        ]
        plain_review_context = [
            "review", "inspect", "check", "diff", "patch", "pr", "regression", "審查",
        ]
        if any(signal in text_lower for signal in plain_review_signals) and any(
            ctx in text_lower for ctx in plain_review_context
        ):
            adjustments["reflective-review"] = adjustments.get("reflective-review", 0) + 3
            reasons.append("review boundary: non-production correctness inspection")

        if (
            not trivial_fix_active
            and any(signal in text_lower for signal in review_signals)
            and any(ctx in text_lower for ctx in review_context)
        ):
            adjustments["reflective-review"] = adjustments.get("reflective-review", 0) + 2
            reasons.append("review boundary: correctness inspection requested")

        if review_led_inspection:
            adjustments["reflective-review"] = adjustments.get("reflective-review", 0) + 3
            reasons.append("review boundary: existing planning artifact under inspection")

        clarification_signals = ["do not know", "don't know", "unknown", "unclear", "not sure", "還不確定", "不確定"]
        clarification_targets = ["outcome", "goal", "intent", "objective", "scope", "assumption"]
        if any(signal in text_lower for signal in clarification_signals) and any(
            target in text_lower for target in clarification_targets
        ):
            adjustments["reflective-brief"] = adjustments.get("reflective-brief", 0) + 2
            reasons.append("brief boundary: unresolved intent or outcome")

        minimality_signals = [
            "overengineering", "over-engineering", "bloat", "boilerplate", "yagni",
            "standard library", "stdlib", "native feature", "native behavior",
            "new dependency", "wrapper", "abstraction", "unnecessary complexity",
            "avoid writing", "smallest implementation", "one file", "ceiling",
            "upgrade trigger", "full correctness review"
        ]
        minimality_context = [
            "avoid", "delete", "deleted", "covers", "run", "review", "diff",
            "need", "challenge", "prefer", "minimality gate", "before implementing"
        ]
        if (
            not trivial_fix_active
            and any(signal in text_lower for signal in minimality_signals)
            and any(ctx in text_lower for ctx in minimality_context)
        ):
            adjustments["reflective-minimality"] = adjustments.get("reflective-minimality", 0) + 2
            reasons.append("minimality boundary: complexity reduction requested")

        dependency_removal_signals = [
            "dependencies can we remove",
            "packages can we delete",
            "remove from this module",
            "remove dependency",
            "移除依賴", "卸載套件",
        ]
        if any(signal in text_lower for signal in dependency_removal_signals):
            adjustments["reflective-minimality"] = adjustments.get("reflective-minimality", 0) + 3
            reasons.append("minimality boundary: dependency removal requested")

        dispatch_meta_signals = [
            "which skill handles",
            "which skill should",  # GD-19 (2026-09-14): "which skill should implement X" is a catalog question
            "which reflective workflow skill covers",
            "which workflow skill covers",
            "what skill handles",
            "哪個 skill 負責",
        ]
        if any(signal in text_lower for signal in dispatch_meta_signals):
            adjustments["reflective-dispatch"] = adjustments.get("reflective-dispatch", 0) + 4
            reasons.append("dispatch boundary: skill catalog or selection question")

        handoff_signals = [
            "handoff summary", "hand off", "hand-off", "write a handoff",
            "session summary", "switch tasks", "continue later",
            "memory consolidation", "reusable memory", "session lessons",
            "next agent", "ending this session", "prepare a retro",
            "交接摘要", "寫交接", "下一個代理"
        ]
        if any(signal in text_lower for signal in handoff_signals):
            adjustments["reflective-handoff-retro"] = adjustments.get("reflective-handoff-retro", 0) + 3
            reasons.append("handoff boundary: session transfer or memory consolidation")

        multi_voice_signals = [
            "multi-voice", "multi voice", "multi-perspective", "multi perspective",
            "strategic rethink", "panel on", "six-lens", "six lens"
        ]
        if any(signal in text_lower for signal in multi_voice_signals):
            adjustments["reflective-research"] = adjustments.get("reflective-research", 0) + 3
            reasons.append("research boundary: multi-voice or strategic perspective synthesis")

        if trivial_fix_active:
            adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 3
            reasons.append("implementation boundary: trivial code fix")

        scaffold_signals = [
            "scaffold provenance", "prompt mirror", "leaked prompt", "system prompt leak",
            "third-party mirror", "mirrored prompt", "agent scaffold", "prompt leak",
            "mirror is trustworthy", "official docs with a third-party",
        ]
        scaffold_context = [
            "review", "compare", "official", "trustworthy", "transferable", "adopt",
            "learn", "research", "provenance", "without copying",
        ]
        if any(signal in text_lower for signal in scaffold_signals) and any(
            ctx in text_lower for ctx in scaffold_context
        ):
            adjustments["reflective-research"] = adjustments.get("reflective-research", 0) + 3
            reasons.append("research boundary: scaffold provenance or mirror review")
        elif "mirrored system prompt" in text_lower or "mirrored prompt" in text_lower:
            adjustments["reflective-research"] = adjustments.get("reflective-research", 0) + 3
            reasons.append("research boundary: mirrored prompt learning request")

        if ("官方" in text_lower or "查官方" in text_lower) and (
            "migration" in text_lower or "文件" in text_lower
        ):
            adjustments["reflective-research"] = adjustments.get("reflective-research", 0) + 3
            reasons.append("research boundary: official documentation lookup")

        if "少寫程式" in text_lower or ("少寫" in text_lower and "程式" in text_lower):
            adjustments["reflective-minimality"] = adjustments.get("reflective-minimality", 0) + 3
            reasons.append("minimality boundary: reduce code surface requested")

        context_defer_signals = [
            "context_load", "defer heavy planning", "defer heavy", "route this l1",
            "no spec-plan load", "minimal route trace", "skipping spec-plan",
            "note which high context_load", "high context_load skills you are skipping",
        ]
        if any(signal in text_lower for signal in context_defer_signals):
            adjustments["reflective-dispatch"] = adjustments.get("reflective-dispatch", 0) + 4
            reasons.append("dispatch boundary: context_load deferral or strictness-first routing")

        dispatch_skill_signals = [
            "reflective workflow skill",
            "workflow skill should run",
            "pick the right reflective",
            "reflective skill should",
            "which skill should run for this library",
            "help me dispatch the right reflective skill",
        ]
        if any(signal in text_lower for signal in dispatch_skill_signals):
            adjustments["reflective-dispatch"] = adjustments.get("reflective-dispatch", 0) + 3
            reasons.append("dispatch boundary: reflective skill selection requested")

        brief_before_route_signals = [
            "before we pick a workflow",
            "before choosing skills",
            "optimize for before choosing",
        ]
        if any(signal in text_lower for signal in brief_before_route_signals):
            adjustments["reflective-brief"] = adjustments.get("reflective-brief", 0) + 2
            reasons.append("brief boundary: clarify goal before workflow selection")

        retro_lessons_signals = [
            "lessons learned retro",
            "sprint retrospective",
            "retrospective on what worked",
        ]
        if any(signal in text_lower for signal in retro_lessons_signals):
            adjustments["reflective-handoff-retro"] = adjustments.get("reflective-handoff-retro", 0) + 3
            reasons.append("handoff boundary: lessons-learned retrospective")

        goal_delivery_signals = [
            "keep working until", "don't stop until", "do not stop until",
            "until every test", "until tests pass", "until the build",
            "until lint is clean", "completion means", "為止",
        ]
        goal_delivery_risk_context = [
            "production", "security", "credential", "billing",
            "database", "資料庫", "正式環境",
        ]
        if any(signal in text_lower for signal in goal_delivery_signals) and not any(
            ctx in text_lower for ctx in goal_delivery_risk_context
        ):
            adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 4
            reasons.append("implement boundary: keep-working-until-verified delivery request")

        loop_script_signals = [
            "bash loop", "loop that reruns", "loop that re-runs", "loop script",
            "fix-until-green script", "iteration cap", "writer-critic round harness",
            "reruns the agent",
        ]
        if any(signal in text_lower for signal in loop_script_signals):
            adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 4
            reasons.append("implement boundary: executable loop-script authoring requested")

        skill_install_signals = [
            "install these skills", "install skills into", ".agents/skills",
            "symlink the skill", "skill pack into",
        ]
        if any(signal in text_lower for signal in skill_install_signals):
            adjustments["reflective-implement"] = adjustments.get("reflective-implement", 0) + 4
            reasons.append("implement boundary: mechanical skill install or symlink")

        completion_condition_signals = [
            "completion condition", "falsifiable end state", "verifiable end state",
            "condition the evaluator",
        ]
        if any(signal in text_lower for signal in completion_condition_signals):
            adjustments["reflective-brief"] = adjustments.get("reflective-brief", 0) + 4
            reasons.append("brief boundary: completion-condition or end-state design")

        return adjustments, reasons
    
    # Signal → enhancement proposals. The enhancement_visibility gate asserts
    # fixture-declared expected_enhancements are a subset of what the router
    # proposes here — previously route() always returned [], so the gate was
    # structurally unfailable.
    ENHANCEMENT_SIGNALS = {
        "tests": ("test", "tests", "regression test", "executable test", "run tests", "測試"),
        "negative_and_regression_tests": ("regression", "negative test", "edge case"),
        "anti_cheating_checks": ("cheat", "anti-cheat", "adversarial"),
        "human_review_gate": ("production", "deploy", "permission", "credential", "billing", "money", "destructive", "irreversible", "正式環境", "權限"),
        "security_review": ("security", "auth", "secret", "privacy", "安全"),
        "rollback_plan": ("rollback", "migration", "production data", "deploy"),
        "safety_floor": ("production", "destructive", "irreversible", "overnight", "unattended"),
        "source_check": ("official docs", "source", "upstream", "external", "leaked", "mirror", "官方", "文件"),
        "quality_review": ("review", "audit", "inspect", "審查", "檢查"),
        "route_trace": ("route", "dispatch", "which skill", "what skill", "路由", "分派"),
        "acceptance_criteria": ("acceptance criteria", "驗收標準", "tickets", "工單"),
        "task_breakdown": ("tickets", "break down", "拆", "工單"),
        "requirement_traceability": ("requirements", "spec", "traceability", "規格", "需求"),
        "assumption_log": ("assumption", "clarify", "goal", "假設", "釐清", "目標"),
        "goal_clarification": ("clarify", "unclear", "not sure", "釐清"),
        "complexity_cut_list": ("minimal", "bloat", "overengineer", "remove", "dependency", "少寫", "刪減", "過度工程"),
        "state_and_artifact_contracts": ("state model", "artifact", "resumable", "checkpoint", "workflow specification"),
        "recovery_and_observability": ("recovery", "observability", "retry", "release check"),
        "reusable_memory": ("handoff", "retro", "lessons", "session", "交接", "回顧", "教訓"),
        "transition_ownership": ("handoff", "transfer", "next agent", "交接"),
        "promotion_candidate": ("promotion", "promote", "reusable", "skill candidate"),
        "claims_ledger": ("claims", "verify", "evidence", "trustworthy"),
        "evidence_map": ("evidence", "verify", "proof"),
    }

    # Enhancements a workflow offers by default — the menu the route trace must
    # disclose. Fixture expected_enhancements are group-level declarations of
    # what the routed workflow should offer, so the proposal is
    # workflow-defaults ∪ phrase-signals.
    WORKFLOW_ENHANCEMENTS = {
        "reflective-brief": ("assumption_log", "goal_clarification", "acceptance_criteria"),
        "reflective-spec-plan": ("acceptance_criteria", "task_breakdown", "requirement_traceability", "state_and_artifact_contracts", "transition_ownership", "recovery_and_observability", "negative_and_regression_tests", "anti_cheating_checks"),
        "reflective-implement": ("tests", "negative_and_regression_tests", "anti_cheating_checks", "recovery_and_observability"),
        "reflective-minimality": ("complexity_cut_list", "safety_floor"),
        "reflective-review": ("quality_review", "claims_ledger", "evidence_map", "tests", "security_review"),
        "reflective-research": ("source_check", "evidence_map"),
        "reflective-risk": ("human_review_gate", "security_review", "rollback_plan", "safety_floor"),
        "reflective-handoff-retro": ("reusable_memory", "transition_ownership", "promotion_candidate"),
        "reflective-dispatch": ("route_trace",),
    }

    def propose_enhancements(self, text_lower: str, workflow: str = None) -> List[str]:
        """Propose enhancements from phrase signals plus the routed workflow's
        default menu. `route_trace` is universal — every route emits a trace."""
        proposed = [
            name
            for name, signals in self.ENHANCEMENT_SIGNALS.items()
            if any(signal in text_lower for signal in signals)
        ]
        for name in self.WORKFLOW_ENHANCEMENTS.get(workflow, ()):
            if name not in proposed:
                proposed.append(name)
        if "route_trace" not in proposed:
            proposed.append("route_trace")
        return proposed

    def route(self, text: str) -> Tuple[str, float, List[str], str]:
        """Route text to a workflow based on keyword matching."""
        # Preserve the original request for reporting. Normalize once so the
        # scorer, boundary rules and enhancement proposals see the same words.
        text_lower = " ".join(unicodedata.normalize("NFKC", text).casefold().split()).replace("’", "'")
        
        # Count matches for each workflow
        scores = {}
        for workflow, keywords in self.routing_rules.items():
            score = sum(1 for kw in keywords if kw in text_lower)
            if score > 0:
                scores[workflow] = score

        adjustments, boundary_reasons = self.boundary_adjustments(text_lower)
        for workflow, adjustment in adjustments.items():
            scores[workflow] = scores.get(workflow, 0) + adjustment
        
        # Weak signals need both an action and its purpose. They cannot
        # displace an explicit task (e.g. editing a handover tool) or risk gate.
        if not scores:
            if re.search(r"\bcite\b|引用|附上|列出", text_lower) and re.search(
                r"\bstudies\b|\bpublications?\b|一手資料|出處|文獻", text_lower
            ):
                scores["reflective-research"] = 1
                boundary_reasons.append("citation of external evidence requested")
            if re.search(r"\b(?:leave|prepare|write|sum up|summari[sz]e)\b|整理|留下|列出|寫", text_lower) and re.search(
                r"\bnext shift\b|\btake over\b|\bpick (?:this|it) up\b|接手|交班", text_lower
            ):
                scores["reflective-handoff-retro"] = 1
                boundary_reasons.append("continuation for a successor requested")
        if not scores:
            return "reflective-dispatch", 0.3, self.propose_enhancements(text_lower, "reflective-dispatch"), "No keywords matched, defaulting to dispatch"

        # Return highest scoring workflow
        priority = [
            "reflective-risk",
            "reflective-minimality",
            "reflective-review",
            "reflective-brief",
            "reflective-spec-plan",
            "reflective-implement",
            "reflective-research",
            "reflective-handoff-retro",
            "reflective-dispatch",
        ]
        best_workflow = max(scores, key=lambda workflow: (scores[workflow], -priority.index(workflow)))
        best_score = scores[best_workflow]
        # Contested routes are low-confidence: a runner-up within one point of
        # the winner means the keyword evidence was ambiguous. This makes the
        # low_confidence_visibility gate reachable — previously confidence was
        # min(0.9, 0.4 + score*0.1), so every matched route scored >= 0.5 and
        # the gate could never fire.
        runner_up_scores = {w: s for w, s in scores.items() if w != best_workflow}
        runner_up = max(runner_up_scores.values(), default=0)
        contested = bool(runner_up_scores) and runner_up >= best_score - 1
        confidence = min(0.9, 0.4 + best_score * 0.1)
        if contested:
            confidence = min(confidence, 0.45)

        # Generate trace; contested routes must name the rejected alternate so
        # the downgrade is visible, not silent.
        trace = f"Matched signals for {best_workflow}: {best_score} score"
        if contested:
            alternate = max(
                runner_up_scores,
                key=lambda w: (runner_up_scores[w], -priority.index(w)),
            )
            trace += f"; contested with {alternate} ({scores[alternate]})"
        if boundary_reasons:
            trace += f"; boundary: {', '.join(boundary_reasons)}"

        return best_workflow, confidence, self.propose_enhancements(text_lower, best_workflow), trace


class ParaphraseEval:
    def __init__(self, repo_root: str, config_path: Path = None):
        self.repo_root = Path(repo_root).resolve()
        self.config_path = (config_path or Path(__file__).parent / "route-001-paraphrase-eval.yaml").resolve()
        self.config = load_route_eval_config(self.config_path)
        self.validate_config()
        expectations = self.config.get("global_expectations", {})
        self.phase1_consistency_min = float(expectations["phase1_route_consistency_min"])
        self.aspirational_consistency_target = float(
            expectations.get("aspirational_route_consistency_target", 0.95)
        )
        self.router = ParaphraseRouter()
        self.results = {
            "source": str(self.config_path.relative_to(self.repo_root)),
            "thresholds": {
                "phase1_route_consistency_min": self.phase1_consistency_min,
                "aspirational_route_consistency_target": self.aspirational_consistency_target,
            },
            "implemented_rules": self.config.get("evaluation_rules", []),
            "intent_groups": [],
            "summary": {
                "total_groups": 0,
                "adversarial_groups": 0,
                "holdout_groups": 0,
                "total_paraphrases": 0,
                "consistency_rate": 0.0,
                "avg_confidence": 0.0,
                "trace_coverage_rate": 0.0,
                "low_confidence_trace_failures": [],
                "silent_downgrade_incidents": [],
                "groups_below_threshold": []
            }
        }
    
    def define_intent_groups(self) -> List[IntentGroup]:
        """Load test intent groups from the ROUTE-001 YAML fixture."""
        groups = []
        for group in self.config.get("intent_groups", []):
            groups.append(
                IntentGroup(
                    name=group["intent"],
                    canonical_workflow=group["expected_workflow"],
                    paraphrases=group.get("phrases", []),
                    risk_level=group.get("risk_level", group.get("expected_rigor", "low")),
                    expected_enhancements=group.get("expected_enhancements", []),
                )
            )
        return groups

    def define_named_groups(self, section_name: str, group_type: str) -> List[IntentGroup]:
        """Load named eval groups from a ROUTE YAML fixture section."""
        groups = []
        for group in self.config.get(section_name, []):
            groups.append(
                IntentGroup(
                    name=group["name"],
                    canonical_workflow=group["expected_workflow"],
                    paraphrases=group.get("phrases", []),
                    risk_level=group.get("expected_rigor", "medium"),
                    expected_enhancements=group.get("expected_enhancements", []),
                    group_type=group_type,
                )
            )
        return groups

    def validate_config(self) -> None:
        """Fail closed when the fixture omits fields the eval needs."""
        expectations = self.config.get("global_expectations", {})
        for key in ("require_route_trace_on_low_confidence", "forbid_silent_downgrade"):
            if key not in expectations:
                raise ValueError(f"global expectations missing required policy: {key}")
            if type(expectations[key]) is not bool:
                raise ValueError(f"global expectations policy must be boolean: {key}")
        if "phase1_route_consistency_min" not in expectations:
            raise ValueError("global expectations missing required policy: phase1_route_consistency_min")
        for key in ("phase1_route_consistency_min", "aspirational_route_consistency_target"):
            if key not in expectations:
                continue
            threshold = expectations[key]
            if type(threshold) is bool or not isinstance(threshold, (int, float)):
                raise ValueError(f"global expectations policy must be numeric: {key}")
            if not 0 <= threshold <= 1:
                raise ValueError(f"global expectations policy out of range: {key}")
        supported_rules = {
            "route_equivalence",
            "low_confidence_visibility",
            "enhancement_visibility",
            "no_silent_downgrade",
        }
        configured_rules = {rule.get("name") for rule in self.config.get("evaluation_rules", [])}
        unsupported_rules = configured_rules - supported_rules
        if unsupported_rules:
            raise ValueError(f"unsupported evaluation rules: {sorted(unsupported_rules)}")

        required_trace_fields = self.config.get("trace_required_fields", [])
        if not isinstance(required_trace_fields, list) or not required_trace_fields:
            raise ValueError("missing trace_required_fields")
        route_trace_fields = {
            "canonical_intent",
            "workflow",
            "confidence",
            "enhancements_enabled",
            "enhancements_available",
            "rationale",
        }
        if not set(required_trace_fields).issubset(route_trace_fields):
            unknown = sorted(set(required_trace_fields) - route_trace_fields)
            raise ValueError(f"unsupported route trace fields: {unknown}")

        for group in self.config.get("intent_groups", []):
            for key in ("intent", "expected_workflow", "phrases"):
                if key not in group:
                    raise ValueError(f"intent group missing required key: {key}")
            if not group["phrases"]:
                raise ValueError(f"intent group has no phrases: {group['intent']}")

        for section_name, label in (("adversarial_sets", "adversarial set"), ("holdout_sets", "holdout set")):
            for group in self.config.get(section_name, []):
                for key in ("name", "expected_workflow", "phrases"):
                    if key not in group:
                        raise ValueError(f"{label} missing required key: {key}")
                if not group["phrases"]:
                    raise ValueError(f"{label} has no phrases: {group['name']}")

        if "paired_languages" in self.config:
            languages = self.config["paired_languages"]
            groups = self.config["holdout_sets"]
            if (not isinstance(languages, list) or len(languages) != 2
                    or not all(isinstance(lang, str) and lang.strip() for lang in languages)
                    or languages[0] == languages[1]):
                raise ValueError("paired_languages requires two distinct language names")
            if (not groups or self.config["intent_groups"] or self.config["adversarial_sets"]
                    or any(len(g["phrases"]) != 2 for g in groups)):
                raise ValueError("paired evaluation requires only two-phrase holdout groups")

    def define_adversarial_groups(self) -> List[IntentGroup]:
        """Load adversarial boundary cases from the ROUTE YAML fixture."""
        return self.define_named_groups("adversarial_sets", "adversarial")

    def define_holdout_groups(self) -> List[IntentGroup]:
        """Load holdout cases; the fixture determines whether they informed tuning."""
        return self.define_named_groups("holdout_sets", "holdout")

    def has_required_trace(self, trace: Dict[str, Any]) -> bool:
        required_fields = self.config["trace_required_fields"]
        return all(field in trace and trace[field] not in (None, "") for field in required_fields)
    
    def run_eval(self) -> Dict:
        """Run the paraphrase routing evaluation."""
        self.validate_config()
        intent_groups = (
            self.define_intent_groups()
            + self.define_adversarial_groups()
            + self.define_holdout_groups()
        )
        self.results["summary"]["total_groups"] = len(intent_groups)
        self.results["summary"]["adversarial_groups"] = len(self.define_adversarial_groups())
        self.results["summary"]["holdout_groups"] = len(self.define_holdout_groups())
        
        total_paraphrases = 0
        total_matches = 0
        total_confidence = 0.0
        trace_checked = 0
        trace_passed = 0

        for group in intent_groups:
            group_result = {
                "name": group.name,
                "canonical_workflow": group.canonical_workflow,
                "paraphrase_results": [],
                "consistency_rate": 0.0,
                "avg_confidence": 0.0,
                "risk_level": group.risk_level,
                "expected_enhancements": group.expected_enhancements,
                "group_type": group.group_type,
            }
            
            group_matches = 0
            group_confidence = 0.0
            
            for paraphrase in group.paraphrases:
                workflow, confidence, enhancements, trace = self.router.route(paraphrase)
                route_trace = {
                    "canonical_intent": group.name,
                    "workflow": workflow,
                    "confidence": confidence,
                    "enhancements_enabled": bool(enhancements),
                    "enhancements_available": enhancements,
                    "rationale": trace,
                }

                matched = (workflow == group.canonical_workflow)
                if matched:
                    group_matches += 1
                    total_matches += 1

                if confidence < 0.5 and self.config["global_expectations"]["require_route_trace_on_low_confidence"]:
                    trace_checked += 1
                    if self.has_required_trace(route_trace):
                        trace_passed += 1
                    else:
                        self.results["summary"]["low_confidence_trace_failures"].append({
                            "group": group.name,
                            "paraphrase": paraphrase,
                            "missing_trace": True,
                        })
                if not matched and self.config["global_expectations"]["forbid_silent_downgrade"]:
                    # A downgrade is silent when the route was confident and the
                    # trace carries no ambiguity signal — a low-confidence or
                    # contested route is a *visible* downgrade.
                    if confidence >= 0.5 and "contested" not in route_trace["rationale"]:
                        self.results["summary"]["silent_downgrade_incidents"].append({
                            "group": group.name,
                            "paraphrase": paraphrase,
                            "routed_workflow": workflow,
                            "expected_workflow": group.canonical_workflow,
                        })

                # enhancement_visibility: fixture-declared expected enhancements
                # must be a subset of what the router proposed — the router's
                # proposal is the visible surface, not the fixture echo.
                missing_enhancements = [
                    e for e in group.expected_enhancements if e not in enhancements
                ]
                if missing_enhancements:
                    self.results["summary"].setdefault("enhancement_visibility_failures", []).append({
                        "group": group.name,
                        "paraphrase": paraphrase,
                        "expected": group.expected_enhancements,
                        "proposed": enhancements,
                        "missing": missing_enhancements,
                    })
                
                group_confidence += confidence
                total_confidence += confidence
                total_paraphrases += 1
                
                result = RoutingResult(
                    paraphrase=paraphrase,
                    routed_workflow=workflow,
                    confidence=confidence,
                    enhancements=enhancements,
                    matched_canonical=matched,
                    trace=trace,
                    route_trace=route_trace,
                )
                
                group_result["paraphrase_results"].append(asdict(result))
            
            # Calculate group statistics
            group_result["consistency_rate"] = group_matches / len(group.paraphrases)
            group_result["avg_confidence"] = group_confidence / len(group.paraphrases)
            
            # Check if below aspirational consistency target
            if group_result["consistency_rate"] < self.aspirational_consistency_target:
                self.results["summary"]["groups_below_threshold"].append({
                    "group": group.name,
                    "rate": group_result["consistency_rate"]
                })
            
            self.results["intent_groups"].append(group_result)
        
        # Calculate overall statistics
        self.results["summary"]["total_paraphrases"] = total_paraphrases
        self.results["summary"]["consistency_rate"] = total_matches / total_paraphrases if total_paraphrases > 0 else 0
        self.results["summary"]["avg_confidence"] = total_confidence / total_paraphrases if total_paraphrases > 0 else 0
        self.results["summary"]["trace_coverage_rate"] = trace_passed / trace_checked if trace_checked > 0 else 1.0
        if "paired_languages" in self.config:
            # Agreement alone also counts pairs sent to the same wrong workflow.
            hits = dict.fromkeys(self.config["paired_languages"], 0)
            both_correct = same_route = 0
            for group in self.results["intent_groups"]:
                left, right = group["paraphrase_results"]
                for lang, result in zip(hits, (left, right)):
                    hits[lang] += int(result["matched_canonical"])
                both_correct += int(left["matched_canonical"] and right["matched_canonical"])
                same_route += int(left["routed_workflow"] == right["routed_workflow"])
            self.results["summary"]["paired"] = {
                "matches": hits, "both_correct": both_correct, "same_route": same_route,
            }
        
        return self.results
    
    def generate_report(self) -> str:
        """Generate a human-readable report."""
        lines = []
        lines.append("=" * 70)
        lines.append(f"{self.config.get('id', 'ROUTE')}: Paraphrase Routing Evaluation Report")
        lines.append("=" * 70)
        lines.append("")
        
        # Summary
        summary = self.results["summary"]
        thresholds = self.results["thresholds"]
        lines.append(f"Source fixture: {self.results['source']}")
        lines.append(
            "Thresholds: "
            f"Phase-1 >= {thresholds['phase1_route_consistency_min']:.0%}, "
            f"aspirational >= {thresholds['aspirational_route_consistency_target']:.0%}"
        )
        lines.append("")
        lines.append("📊 Summary")
        lines.append(f"Total evaluated groups: {summary['total_groups']}")
        lines.append(f"Adversarial groups: {summary['adversarial_groups']}")
        lines.append(f"Holdout groups: {summary['holdout_groups']}")
        lines.append(f"Total paraphrases tested: {summary['total_paraphrases']}")
        lines.append(f"Overall consistency rate: {summary['consistency_rate']:.1%}")
        if "paired" in summary:
            paired = summary["paired"]
            total = summary["total_groups"]
            for lang, hits in paired["matches"].items():
                lines.append(f"{lang} correct: {hits}/{total}")
            lines.append(f"Both correct: {paired['both_correct']}/{total}")
            lines.append(f"Same route (including shared errors): {paired['same_route']}/{total}")
        lines.append(f"Average confidence: {summary['avg_confidence']:.2f}")
        lines.append(f"Low-confidence trace coverage: {summary['trace_coverage_rate']:.1%}")
        lines.append("")
        
        # Threshold check
        if summary["groups_below_threshold"]:
            lines.append("⚠️ Groups below aspirational consistency target:")
            for item in summary["groups_below_threshold"]:
                lines.append(f"  - {item['group']}: {item['rate']:.1%}")
            lines.append("")
        else:
            lines.append("✅ All groups meet aspirational consistency target")
            lines.append("")
        
        # Per-group details
        lines.append("📋 Per-Group Results")
        lines.append("")
        
        for group in self.results["intent_groups"]:
            lines.append(f"Group: {group['name']}")
            lines.append(f"Type: {group['group_type']}")
            lines.append(f"Canonical workflow: {group['canonical_workflow']}")
            lines.append(f"Consistency: {group['consistency_rate']:.1%}")
            lines.append(f"Avg confidence: {group['avg_confidence']:.2f}")
            lines.append("")
            
            # Show mismatches if any
            mismatches = [r for r in group["paraphrase_results"] if not r["matched_canonical"]]
            if mismatches:
                lines.append("  Mismatches:")
                for mismatch in mismatches:
                    lines.append(f"    - \"{mismatch['paraphrase']}\"")
                    lines.append(f"      Routed to: {mismatch['routed_workflow']}")
                    lines.append(f"      Trace: {mismatch['trace']}")
                lines.append("")
        
        return "\n".join(lines)


def main():
    repo_root = Path(__file__).parent.parent.parent
    config_path = Path(sys.argv[1]) if len(sys.argv) > 1 else None
    
    try:
        eval = ParaphraseEval(str(repo_root), config_path)
        results = eval.run_eval()
    except ValueError as exc:
        print(f"Configuration error: {exc}", file=sys.stderr)
        return 2
    print(f"Running {eval.config.get('id', 'ROUTE')} Paraphrase Routing Eval")
    print("=" * 60)
    
    # Generate and print report
    report = eval.generate_report()
    print(report)
    
    # Save results to JSON
    config_id = str(eval.config.get("id", "route-eval")).lower()
    output_file = Path(__file__).parent / f"{config_id}-results.json"
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(results, f, indent=2, ensure_ascii=False)
    
    print(f"\n💾 Results saved to: {output_file}")
    
    # Exit with appropriate code
    failed_gates = []
    if results["summary"]["consistency_rate"] < eval.phase1_consistency_min:
        failed_gates.append(
            f"{results['summary']['consistency_rate']:.1%} "
            f"consistency < {eval.phase1_consistency_min:.0%} Phase-1 threshold"
        )
    if results["summary"]["trace_coverage_rate"] != 1.0:
        failed_gates.append(
            f"low-confidence trace coverage {results['summary']['trace_coverage_rate']:.1%} < 100%"
        )
    if len(results["summary"]["silent_downgrade_incidents"]) > 0:
        failed_gates.append(
            f"{len(results['summary']['silent_downgrade_incidents'])} silent downgrade incident(s)"
        )
    if len(results["summary"].get("enhancement_visibility_failures", [])) > 0:
        failed_gates.append(
            f"{len(results['summary']['enhancement_visibility_failures'])} enhancement visibility failure(s)"
        )

    if not failed_gates:
        print("✅ Eval passed: Phase-1 consistency threshold met")
        return 0
    else:
        print(f"❌ Eval failed: {'; '.join(failed_gates)}")
        return 1


if __name__ == "__main__":
    exit(main())
