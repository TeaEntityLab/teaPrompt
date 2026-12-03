Language: English | [繁體中文](README.zh-TW.md)

# TeaPrompt

TeaPrompt is a reflective prompt and workflow library for AI-assisted engineering work.

Core principle:

```text
Doing the right thing > doing things right.
```



## North Star

TeaPrompt helps humans and host agents choose the **right amount of rigor** for a task, record **why** decisions were made, and verify outcomes with **evidence** — using composable prompt layers, [nine core workflow skills plus optional registered domain packs](reflective-prompt-library/skills/skill-map.md) as natural-language harness policy, **without** operating its own agent runtime.

Full library docs: [reflective-prompt-library/README.md](reflective-prompt-library/README.md).

## Orientation

New here? Read in this order:

1. `README.md` — North Star: what TeaPrompt is and is not.
2. [reflective-prompt-library/README.md](reflective-prompt-library/README.md) — the layers and how to compose them.
3. [reflective-prompt-library/FIELD_MANUAL.md](reflective-prompt-library/FIELD_MANUAL.md) — 11 empirically earned engineering laws and trust-boundary invariants.
4. [reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.md](reflective-prompt-library/skills/SKILL_TRIGGER_CHEATSHEET.md) — pick a workflow skill fast.
5. [reflective-prompt-library/METHODOLOGY_MAP.md](reflective-prompt-library/METHODOLOGY_MAP.md) — the principles behind the layers.
6. [reflective-prompt-library/SKILL_INSTALLATION.md](reflective-prompt-library/SKILL_INSTALLATION.md) — install the skills into your agent host.

Maintainers and governance operators start at [reflective-prompt-library/06-repo/AGENTS.md](reflective-prompt-library/06-repo/AGENTS.md) and the GLOSSARY's Governance Maintenance Playbook instead.

## Quick Start

Use the prompt library directly:

```text
reflective-prompt-library/README.md
```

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
- **Empirical status:** `make all` checks repository structure, link integrity, metadata, and seeded routing guards — it does not prove host-agent compliance or whole-skill behavioral efficacy, which remains unproven/inconclusive across completed trials ([PROJECT_KNOWLEDGE.md](reflective-prompt-library/PROJECT_KNOWLEDGE.md#current-direction)).

The repository contains:

- `reflective-prompt-library/`: reusable Markdown prompts for thinking, planning, implementation, review, research, risk handling, and context handoff.
- `reflective-prompt-library/skills/`: concise `SKILL.md` workflow wrappers that turn the prompt library into practical agent workflows.
- `reflective-prompt-library/plans/`: decision records, research archive, eval fixtures, and deferred automation candidates.
- `reflective-prompt-library/SKILL_INSTALLATION.md`: install instructions for Claude Code, Codex, Cursor, Antigravity CLI / IDE, and OpenCode.
- `reflective-prompt-library/METHODOLOGY_MAP.md`: classification map for choosing the right strictness level.
- `reflective-prompt-library/LANGUAGE_POLICY.md`: language policy for English operational docs and localized prompt sources.
- `surveys/`: survey notes on external models and tools, kept as reference evidence.

## Design Philosophy

TeaPrompt keeps prompts and workflows separate:

- Prompts provide nuance, judgment frames, and reusable wording.
- Skills provide repeatable execution shape — they are prompt-level workflow descriptors interpreted by the user's agent runtime, not a multi-agent orchestration layer.
- Plans preserve research, decision records, and deferred automation candidates without turning archive notes into current operating rules.

The workflow layer intentionally uses a small number of broad, composable skills instead of one skill per prompt.

## License

MIT. See [LICENSE](LICENSE).
