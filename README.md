Language: English | [繁體中文](README.zh-TW.md)

# TeaPrompt

TeaPrompt is a reflective prompt and workflow library for AI-assisted engineering work.

Core principle:

```text
Doing the right thing > doing things right.
```



## North Star

TeaPrompt helps humans and host agents choose the **right amount of rigor** for a task, record **why** decisions were made, and verify outcomes with **evidence** — using composable prompt layers, [nine core workflow skills plus optional registered domain packs](reflective-prompt-library/skills/skill-map.md) as natural-language harness policy, **without** operating its own agent runtime.

**[Try one task without installing anything](reflective-prompt-library/README.md#try-one-task).** A new stock importer needs a different column name. Can you support it without breaking the old one? See what to ask, what to check, and when to stop.

## Find a decision or example

| Question | Start here | Check the evidence |
| --- | --- | --- |
| Can the next worker act on this reply? | [Handoff workflow](reflective-prompt-library/skills/reflective-handoff-retro/SKILL.md#handoff-workflow) | [Score the next action](reflective-prompt-library/skills/examples/reflective-handoff-retro.examples.md#score-the-next-action) · [What went wrong in a trial](reflective-prompt-library/plans/QUALITY_GATES_SUMMARY.md#task-outcomes) |
| Does routing work in both languages? | [How cases are held out](reflective-prompt-library/plans/ROUTING_CONTRACT.md#r8-holdout-before-tune) | [Matched English and Traditional Chinese results](reflective-prompt-library/plans/QUALITY_GATES_SUMMARY.md#paired-language-results) |
| Did we adopt something from a survey? | [Decision index](reflective-prompt-library/PROJECT_KNOWLEDGE.md#decision-index) | [Find the source and its disposition](reflective-prompt-library/plans/external-adoption-case-studies-2026-06-20.md#case-comparison) |

From the repository root, search for a term, skill name or case ID:

```bash
python3 reflective-prompt-library/plans/prompt_composer.py --search INV-7
```

This read-only search lists up to three `path:line` locations per kind. It matches literal text without regard to case, preferring names, then headings, then other lines. Try `handoff` or `ROUTE-005`. A record is evidence to read, not an instruction to follow.

## Orientation

New here? Read in this order:

1. `README.md` — North Star: what TeaPrompt is and is not.
2. [reflective-prompt-library/README.md](reflective-prompt-library/README.md) — the layers and how to compose them.
3. [Field manual](reflective-prompt-library/FIELD_MANUAL.md) — engineering lessons, their evidence and limits.
4. [reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.md](reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.md) — pick a workflow skill fast.
5. [reflective-prompt-library/METHODOLOGY_MAP.md](reflective-prompt-library/METHODOLOGY_MAP.md) — the principles behind the layers.
6. [reflective-prompt-library/SKILL_INSTALLATION.md](reflective-prompt-library/SKILL_INSTALLATION.md) — install the skills into your agent host.

Maintainers and governance operators start at [reflective-prompt-library/06-repo/AGENTS.md](reflective-prompt-library/06-repo/AGENTS.md) and the GLOSSARY's Governance Maintenance Playbook instead.

## Quick Start

For your own task, pick a [prompt by situation](reflective-prompt-library/README.md#use-case-selection). Copy its prompt block into your chat and replace the example inputs. If the goal is unclear, start with [Task Start](reflective-prompt-library/02-engineering/task-start.md).

Or install a whole skill directory (never `SKILL.md` alone, since some domain packs ship sibling `TEMPLATES.md`/`ARTIFACTS.md` files) into a compatible skills root:

```text
.claude/skills/<skill-name>/
~/.codex/skills/<skill-name>/
.agents/skills/<skill-name>/
```

For host-specific paths and the CLI installer (`./scripts/install-skills.sh --dest <dir>`), see [Skill Installation Guide](reflective-prompt-library/SKILL_INSTALLATION.md).

For repository method boundaries, see [Methodology Map](reflective-prompt-library/METHODOLOGY_MAP.md).
For workflow-skill trigger cues, see [Skill Trigger Cheatsheet](reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.md).
For language conventions, see [Language Policy](reflective-prompt-library/LANGUAGE_POLICY.md).

Recommended starting points:

- `reflective-dispatch`: choose the smallest useful workflow.
- `reflective-brief`: clarify goals, assumptions, scope, acceptance criteria, and falsifiability.
- `reflective-spec-plan`: write specs, usage-first docs, and task slices.
- `reflective-implement`: implement with tests, traceability, and verification.
- `reflective-review`: review code, plans, specs, and AI outputs.
- `reflective-risk`: gate high-risk work before execution.

## Governance

- **Contributing:** [CONTRIBUTING.md](CONTRIBUTING.md) — quality gates, routing maintenance (R8–R13), `make all`
- **Panel record:** [multi-agent-panel-consensus](reflective-prompt-library/plans/multi-agent-panel-consensus-2026-06-25.md) — six-lens Socratic consensus (Rounds 1–101)
- **Operator playbook:** [GLOSSARY.md](reflective-prompt-library/GLOSSARY.md) — Governance Maintenance Playbook
- **What the checks show:** `make all` checks repository structure, links, metadata and seeded routing cases. See [routing results including the independent holdouts](reflective-prompt-library/plans/QUALITY_GATES_SUMMARY.md#key-metrics) and [what the trials established](reflective-prompt-library/PROJECT_KNOWLEDGE.md#current-direction). A green build proves neither host compliance nor a whole-skill benefit.

The repository contains:

- `reflective-prompt-library/`: reusable Markdown prompts for thinking, planning, implementation, review, research, risk handling, and context handoff.
- `reflective-prompt-library/skills/`: concise `SKILL.md` workflow wrappers that turn the prompt library into practical agent workflows.
- `reflective-prompt-library/plans/`: decision records, research archive, eval fixtures, and deferred automation candidates.
- `reflective-prompt-library/SKILL_INSTALLATION.md`: install instructions for Claude Code, Codex, Cursor, Antigravity CLI / IDE, and OpenCode.
- `reflective-prompt-library/METHODOLOGY_MAP.md`: classification map for choosing the right strictness level.
- `reflective-prompt-library/LANGUAGE_POLICY.md`: language policy for English operational docs and localized prompt sources.
- [Survey catalogue and adoption decisions](reflective-prompt-library/plans/external-adoption-case-studies-2026-06-20.md) in `plans/`; [surveys/](surveys/) holds separate reference notes, not operating rules.

## Design Philosophy

TeaPrompt keeps prompts and workflows separate:

- Prompts provide nuance, judgment frames, and reusable wording.
- Skills provide repeatable execution shape — they are prompt-level workflow descriptors interpreted by the user's agent runtime, not a multi-agent orchestration layer.
- Plans preserve research, decision records, and deferred automation candidates without turning archive notes into current operating rules.

The workflow layer intentionally uses a small number of broad, composable skills instead of one skill per prompt.

## License

MIT. See [LICENSE](LICENSE).
