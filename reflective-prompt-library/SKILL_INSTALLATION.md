Language: English | [繁體中文](SKILL_INSTALLATION.zh-TW.md)

# Skill Installation Guide

Last verified: 2026-11-27

This guide explains how to install the nine TeaPrompt core workflow skills—and, when explicitly wanted, the optional registered domain packs—into Claude Code, Codex, Cursor, Google Antigravity CLI / IDE, and OpenCode.

The source skills live here:

```text
reflective-prompt-library/skills/
  reflective-brief/
  reflective-dispatch/
  reflective-handoff-retro/
  reflective-implement/
  reflective-minimality/    # gate skill — anti-bloat review, not a lifecycle workflow
  reflective-research/
  reflective-review/
  reflective-risk/
  reflective-spec-plan/

  # Optional registered domain packs (host-invoked; not core routing)
  flow-control-generator/
  flow-loop-harness/
  agent-governance-scaffold/
  governed-delivery/
  verification-map-generator/
  headless-agent-cli-contract/
  arm-blinded-eval-harness/
  acceptance-join-validator/
  golden-benchmark-runner/
  router-trace-linter/
```

**Harness policy:** Nine frozen **core** workflow skills with strictness-first routing; registered domain packs are opt-in and remain outside core routing. See [06-repo/AGENTS.md](06-repo/AGENTS.md#harness-policy-nine-skills), [skills/skill-map.md](skills/skill-map.md#registered-domain-packs-not-core-routing), and [skills/SKILL_TRIGGER_CHEATSHEET.md](skills/SKILL_TRIGGER_CHEATSHEET.md).

Each install target expects this shape:

```text
<skills-root>/<skill-name>/SKILL.md
```

Install the whole skill directory, not `SKILL.md` alone. The two flow packs,
`arm-blinded-eval-harness`, `router-trace-linter`, and `governed-delivery` carry
a sibling `TEMPLATES.md`; `agent-governance-scaffold` and `governed-delivery`
carry `ARTIFACTS.md`. Their main contracts name when to load those references.
The copy and symlink helpers below already preserve this package shape;
copied packages need no TeaPrompt checkout to read or instantiate the bodies.

## No Agent Skills support?

If your host cannot discover `SKILL.md` files at all, fall back to the library's prompt layer: paste the relevant skill body and, when its menu selects a template or object, the corresponding sibling reference body into the host's system/custom-instruction surface. Every skill also ends with a `## Prompt Sources` list naming its source prompts. You lose auto-triggering by description, not the method; a main contract's menu alone does not supply the executable or object body.

## Recommended Install Strategy

Use one of these scopes:

| Scope | Best for | Tradeoff |
| --- | --- | --- |
| Project-local | Team/project-specific workflows | Version controlled, but must be copied per repo |
| User-global | Your personal workflows across repos | Easy reuse, but less explicit to teammates |
| Shared `.agents/skills` | Cross-tool project portability | Supported by several tools, but not every host treats it as primary |

For this repository, project-local install is the safest default.

**Copy vs symlink:** use `cp -R` for team installs and published repos. For user-global installs, use `install_skills_pinned` (see [Install helpers](#install-helpers) below): the installed bytes are exactly one named commit and `<destination>/.teaprompt-pins.tsv` stamps that commit. Use `ln -s` or `ln -sfn` only when you develop TeaPrompt in place — a live, unpinned link into this checkout that `plans/verify_installed_skills.py` flags unless `--allow-live` is given.

## Choose an Install Tier

The default commands below install only the nine core `reflective-*` skills.
[Domain packs](skills/skill-map.md#registered-domain-packs-not-core-routing) and companion examples are separate opt-ins.

From the repository root, list the core skills:

```bash
for skill in reflective-prompt-library/skills/reflective-*/; do
  test -f "$skill/SKILL.md" || continue
  echo "$(basename "$skill")"
done
```

The optional domain-pack registry currently contains:

```text
flow-control-generator
flow-loop-harness
agent-governance-scaffold
governed-delivery
verification-map-generator
headless-agent-cli-contract
arm-blinded-eval-harness
acceptance-join-validator
golden-benchmark-runner
router-trace-linter
```

Use the core helpers for the default install. Afterward, call the matching
`install_domain_packs_*` helper with the same destination only when those
host-invoked generator packs (flow scripts, loop harnesses, governance
scaffolding, verification maps) are wanted.

Invocation-mode note (context-load control): on hosts that support user-invoked
skills (e.g. Claude Code's `disable-model-invocation: true` frontmatter), the ten
registered domain packs may be installed user-invoked so their long descriptions stop loading
into every turn's context — they are host-invoked contracts, not
`reflective-dispatch` routes, so core routing never depends on their
auto-discovery. Keep the nine core skills model-invoked; dispatch and the other
core skills reach them by description. Apply the toggle in the installed copy:
the shipped `SKILL.md` frontmatter stays host-portable. **Dated supersession 2026-10-09:** the earlier "five" count is historical; the current count is ten from the live `DOMAIN_PACK_SKILLS` registry in `plans/validate_skill_examples.py`.

Companion examples live under `reflective-prompt-library/skills/examples/` and are part of the host-facing documentation surface. Co-install them when the target host supports companion files or when operators need example output shapes; the examples are not semantic execution proof.

## Quick CLI Wrapper

Instead of pasting the bash functions in [Install helpers](#install-helpers) into each fresh shell, run [scripts/install-skills.sh](../scripts/install-skills.sh) (which extracts and runs those canonical helpers directly) or `make install DEST=<skills-dir>`:

```bash
./scripts/install-skills.sh --dest .claude/skills            # copy 9 core skills
./scripts/install-skills.sh --dest .claude/skills --packs    # also install registered domain packs
./scripts/install-skills.sh --dest ~/.claude/skills --mode pinned --ref HEAD
make install DEST=.claude/skills
```

The wrapper runs the helpers in the checkout it came from; run it only from
a checkout you trust. Relative destinations are resolved from your current
directory. In pinned mode, `--ref` selects both the entries and their bytes
from one commit in the wrapper's checkout. Use `--source DIR` only with copy
or symlink mode. A pin does not pin the wrapper itself.

## Install helpers

Prerequisites: a POSIX `sh` with `cp` and `ln` (`install_skills_pinned`
additionally needs `git`, `tar`, and `mktemp`). Load the definitions below
once per shell from the TeaPrompt repository root. The copy and symlink
helpers accept the destination first and an optional TeaPrompt `skills/`
source directory second; they copy or link only directories containing
`SKILL.md`. `install_skills_pinned` takes a git revision and entry names
instead. These definitions are the single maintained implementation of the
install recipe: the Traditional Chinese companion
(`SKILL_INSTALLATION.zh-TW.md`) invokes the same helpers and keeps no
second copy.

```bash
install_core_skills_copy() {
  local dest="$1"
  local source_root
  source_root="$(cd "${2:-$(pwd)/reflective-prompt-library/skills}" && pwd)" || return 1
  [ -n "$source_root" ] || return 1
  [ -d "$source_root" ] || return 1
  local found=0
  for skill in "$source_root"/reflective-*/; do
    skill="${skill%/}"
    if [ -f "$skill/SKILL.md" ]; then found=1; break; fi
  done
  if [ "$found" -ne 1 ]; then
    echo "no expected core skills in source: $source_root" >&2
    return 1
  fi
  mkdir -p "$dest" || return 1
  for skill in "$source_root"/reflective-*/; do
    skill="${skill%/}"
    test -f "$skill/SKILL.md" || continue
    cp -R "$skill" "$dest/" || return 1
  done
}

install_core_skills_symlink() {
  local dest="$1"
  local source_root
  source_root="$(cd "${2:-$(pwd)/reflective-prompt-library/skills}" && pwd)" || return 1
  [ -n "$source_root" ] || return 1
  [ -d "$source_root" ] || return 1
  local found=0
  for skill in "$source_root"/reflective-*/; do
    skill="${skill%/}"
    if [ -f "$skill/SKILL.md" ]; then found=1; break; fi
  done
  if [ "$found" -ne 1 ]; then
    echo "no expected core skills in source: $source_root" >&2
    return 1
  fi
  mkdir -p "$dest" || return 1
  for skill in "$source_root"/reflective-*/; do
    skill="${skill%/}"
    test -f "$skill/SKILL.md" || continue
    name="$(basename "$skill")"
    if [ -e "$dest/$name" ] && [ ! -L "$dest/$name" ]; then
      echo "refusing to replace existing non-symlink skill directory: $dest/$name" >&2
      return 1
    fi
    ln -sfn "$skill" "$dest/$name" || return 1
  done
}

install_domain_packs_copy() {
  local dest="$1"
  local source_root
  source_root="$(cd "${2:-$(pwd)/reflective-prompt-library/skills}" && pwd)" || return 1
  [ -n "$source_root" ] || return 1
  mkdir -p "$dest" || return 1
  for name in flow-control-generator flow-loop-harness agent-governance-scaffold governed-delivery verification-map-generator headless-agent-cli-contract arm-blinded-eval-harness acceptance-join-validator golden-benchmark-runner router-trace-linter; do
    skill="$source_root/$name"
    test -f "$skill/SKILL.md" || return 1
    cp -R "$skill" "$dest/" || return 1
  done
}

install_domain_packs_symlink() {
  local dest="$1"
  local source_root
  source_root="$(cd "${2:-$(pwd)/reflective-prompt-library/skills}" && pwd)" || return 1
  [ -n "$source_root" ] || return 1
  mkdir -p "$dest" || return 1
  for name in flow-control-generator flow-loop-harness agent-governance-scaffold governed-delivery verification-map-generator headless-agent-cli-contract arm-blinded-eval-harness acceptance-join-validator golden-benchmark-runner router-trace-linter; do
    skill="$source_root/$name"
    test -f "$skill/SKILL.md" || return 1
    if [ -e "$dest/$name" ] && [ ! -L "$dest/$name" ]; then
      echo "refusing to replace existing non-symlink skill directory: $dest/$name" >&2
      return 1
    fi
    ln -sfn "$skill" "$dest/$name" || return 1
  done
}

install_skill_examples_copy() {
  local dest="$1"
  local source_root
  source_root="$(cd "${2:-$(pwd)/reflective-prompt-library/skills}" && pwd)" || return 1
  [ -n "$source_root" ] || return 1
  test -d "$source_root/examples" || return 1
  mkdir -p "$dest" || return 1
  cp -R "$source_root/examples" "$dest/" || return 1
}

install_skill_examples_symlink() {
  local dest="$1"
  local source_root
  source_root="$(cd "${2:-$(pwd)/reflective-prompt-library/skills}" && pwd)" || return 1
  [ -n "$source_root" ] || return 1
  test -d "$source_root/examples" || return 1
  mkdir -p "$dest" || return 1
  if [ -e "$dest/examples" ] && [ ! -L "$dest/examples" ]; then
    echo "refusing to replace existing non-symlink examples directory: $dest/examples" >&2
    return 1
  fi
  ln -sfn "$source_root/examples" "$dest/examples" || return 1
}

install_skills_pinned() {
  local dest="$1"
  local rev="$2"
  local repo commit prefix manifest name target stage previous tmp_manifest
  local work tar_file extracted src_path
  prefix="reflective-prompt-library/skills"
  manifest="$dest/.teaprompt-pins.tsv"
  if [ -z "$dest" ] || [ -z "$rev" ] || [ "$#" -lt 3 ]; then
    echo "usage: install_skills_pinned <destination> <rev> <entry>..." >&2
    return 1
  fi
  shift 2
  repo="$(git rev-parse --show-toplevel 2>/dev/null)" || {
    echo "install_skills_pinned must run inside the TeaPrompt git repository" >&2
    return 1
  }
  commit="$(git -C "$repo" rev-parse --verify --quiet "$rev^{commit}")" || {
    echo "cannot resolve revision to a commit: $rev" >&2
    return 1
  }
  for name in "$@"; do
    case "$name" in
      ""|.*|*[!A-Za-z0-9._-]*)
        echo "refusing unsafe entry name: $name" >&2
        return 1
        ;;
    esac
  done
  for name in "$@"; do
    if ! git -C "$repo" cat-file -e "$commit:$prefix/$name" 2>/dev/null; then
      echo "unknown entry at $commit: $prefix/$name" >&2
      return 1
    fi
  done
  if [ -e "$dest" ] && [ ! -d "$dest" ]; then
    echo "destination is not a directory: $dest" >&2
    return 1
  fi
  for name in "$@"; do
    target="$dest/$name"
    [ -L "$target" ] && continue
    [ ! -e "$target" ] && continue
    if [ -f "$manifest" ] && awk -v n="$name" 'BEGIN{FS="\t"; f=0} $1==n{f=1} END{exit !f}' "$manifest"; then
      continue
    fi
    echo "refusing to replace unpinned path: $target" >&2
    return 1
  done
  mkdir -p "$dest" || return 1
  for name in "$@"; do
    target="$dest/$name"
    stage="$dest/.teaprompt-stage-$name"
    previous="$dest/.teaprompt-prev-$name"
    work="$(mktemp -d "${TMPDIR:-/tmp}/teaprompt-pinned.XXXXXX")" || return 1
    tar_file="$work/entry.tar"
    if ! git -C "$repo" archive --format=tar -o "$tar_file" "$commit" -- "$prefix/$name"; then
      rm -rf "$work"
      echo "git archive failed for $prefix/$name at $commit" >&2
      return 1
    fi
    if ! tar -x -f "$tar_file" -C "$work"; then
      rm -rf "$work"
      echo "archive extraction failed for $prefix/$name at $commit" >&2
      return 1
    fi
    extracted="$work/$prefix/$name"
    if [ ! -e "$extracted" ] && [ ! -L "$extracted" ]; then
      rm -rf "$work"
      echo "archive missing entry for $prefix/$name at $commit" >&2
      return 1
    fi
    rm -rf "$stage"
    if ! mv "$extracted" "$stage"; then
      rm -rf "$work" "$stage"
      echo "staging failed for $name" >&2
      return 1
    fi
    rm -rf "$work"
    if [ -e "$target" ] || [ -L "$target" ]; then
      rm -rf "$previous"
      if ! mv "$target" "$previous"; then
        rm -rf "$stage"
        echo "failed to set aside existing entry: $target" >&2
        return 1
      fi
    fi
    if ! mv "$stage" "$target"; then
      if [ -e "$previous" ] || [ -L "$previous" ]; then
        mv -f "$previous" "$target"
      fi
      rm -rf "$stage"
      echo "failed to install pinned entry: $target" >&2
      return 1
    fi
    src_path="$prefix/$name"
    tmp_manifest="$(mktemp "$dest/.teaprompt-pins.XXXXXX")" || tmp_manifest=""
    if [ -z "$tmp_manifest" ]; then
      rm -rf "$target"
      if [ -e "$previous" ] || [ -L "$previous" ]; then
        mv -f "$previous" "$target"
      fi
      echo "manifest update failed for $name" >&2
      return 1
    fi
    if [ -f "$manifest" ]; then
      if ! awk -v n="$name" 'BEGIN{FS="\t"} $1 != n' "$manifest" > "$tmp_manifest"; then
        rm -f "$tmp_manifest"
        rm -rf "$target"
        if [ -e "$previous" ] || [ -L "$previous" ]; then
          mv -f "$previous" "$target"
        fi
        echo "manifest update failed for $name" >&2
        return 1
      fi
    fi
    if ! printf '%s\t%s\t%s\n' "$name" "$commit" "$src_path" >> "$tmp_manifest"; then
      rm -f "$tmp_manifest"
      rm -rf "$target"
      if [ -e "$previous" ] || [ -L "$previous" ]; then
        mv -f "$previous" "$target"
      fi
      echo "manifest update failed for $name" >&2
      return 1
    fi
    if ! mv "$tmp_manifest" "$manifest"; then
      rm -f "$tmp_manifest"
      rm -rf "$target"
      if [ -e "$previous" ] || [ -L "$previous" ]; then
        mv -f "$previous" "$target"
      fi
      echo "manifest update failed for $name" >&2
      return 1
    fi
    rm -rf "$previous"
  done
}
```

Run these definitions once per shell. Paste them before the first command
below in a fresh shell, including non-interactive shells. Every
helper returns nonzero without reporting success when source resolution,
destination creation, or a copy/link step fails: a missing source directory,
a source with none of the expected core skills, a missing pack skill, or a
missing examples directory fails before the destination is treated as
installed. Core helpers check the expected skills before creating the
destination, so a bad source never leaves an empty install behind. `cp -R`
and `ln -sfn` failures also propagate, independent of caller `errexit`.
`ln -sfn` replaces an existing link; use `ln -sf` if the host `ln` lacks `-n`.
The symlink helpers refuse to replace an existing real file or directory:
they print a refusal, preserve its bytes, and exit nonzero. `ln -sfn` only
replaces an existing symlink, so fresh installs and re-runs over an existing
symlink stay valid. To migrate an owner-managed copy to a link, back up any
local edits, remove or move that destination yourself, then re-run the helper —
the helpers never delete a non-link destination.
Examples below install core skills by default:

```bash
install_core_skills_copy <destination>
install_core_skills_symlink <destination>
```

Opt in to registered domain packs with:

```bash
install_domain_packs_copy <destination>
# or
install_domain_packs_symlink <destination>
```

Co-install companion examples when wanted:

```bash
install_skill_examples_copy <destination>
# or
install_skill_examples_symlink <destination>
```

The installed examples appear at `<destination>/examples/<skill-name>.examples.md`.


Install one skill directly when needed:

```bash
ln -sfn "$(pwd)/reflective-prompt-library/skills/reflective-dispatch" .claude/skills/reflective-dispatch
```

`install_skills_pinned` is the pinned install path, recommended for
user-global installs: the installed bytes are exactly one named commit, and
`<destination>/.teaprompt-pins.tsv` stamps `name`, full commit, and source
path once per entry. It resolves `<rev>` to a full commit, extracts
committed bytes via `git archive` — never working-tree bytes — into a temp
dir, and moves each entry into place so a failure never leaves a
half-written entry. Named entries may be skill directories, the `examples`
directory, or files such as `SKILL_TRIGGER_CHEATSHEET.md`,
`SKILL_TRIGGER_CHEATSHEET.zh-TW.md`, and `skill-map.md`. An existing symlink
or an entry already recorded as pinned may be replaced; it refuses — prints
a message, preserves the bytes, exits nonzero — to replace any other real
file or directory. Unknown entries at that commit, git failures, and copy
failures all return nonzero, independent of caller `errexit`.

```bash
install_skills_pinned "$HOME/.claude/skills" v1.2.3 \
  reflective-brief reflective-dispatch examples SKILL_TRIGGER_CHEATSHEET.md
```

Verify installed skills with the read-only verifier; it prints a per-root
summary and exits nonzero on any FAIL. Without `--root`, it checks every
existing directory among `~/.agents/skills`, `~/.cursor/skills`,
`~/.claude/skills`, `~/.codex/skills`, `~/.gemini/antigravity/skills`,
`~/.gemini/skills`, and `~/.grok/skills`, inspecting only TeaPrompt entries:
symlinks resolving into this checkout, names recorded in
`.teaprompt-pins.tsv`, and symlinks chaining to either. A live symlink fails
unless `--allow-live` is passed — and still fails when dangling or when its
target path has uncommitted changes versus `HEAD`. Pinned entries are
byte-compared against the stamped commit (tamper fails), then flagged stale
when that commit's tree for the path differs from `HEAD`'s unless
`--allow-stale` is passed.

```bash
python3 reflective-prompt-library/plans/verify_installed_skills.py
# or for a single destination:
python3 reflective-prompt-library/plans/verify_installed_skills.py --root "$HOME/.claude/skills"
```

## Claude Code

Claude Code discovers skills from:

| Scope | Path |
| --- | --- |
| Project | `.claude/skills/<skill-name>/SKILL.md` |
| Personal | `~/.claude/skills/<skill-name>/SKILL.md` |

Project install (copy):

```bash
install_core_skills_copy .claude/skills
```

Project install (symlink):

```bash
install_core_skills_symlink .claude/skills
```

Personal install (copy):

```bash
install_core_skills_copy "$HOME/.claude/skills"
```

Personal install (symlink):

```bash
install_core_skills_symlink "$HOME/.claude/skills"
```

Validate:

```bash
find .claude/skills -maxdepth 2 -name SKILL.md -print
```

In Claude Code, ask:

```text
What Skills are available?
```

Notes:

- Claude Code can auto-load relevant skills by `description`.
- You can also invoke a skill directly with `/skill-name`.
- If you created the top-level `.claude/skills` directory after the session started, restart Claude Code.

## Codex

Codex-native install uses `$CODEX_HOME/skills`; when `CODEX_HOME` is unset, the default is:

```text
~/.codex/skills/<skill-name>/SKILL.md
```

Current Codex docs (checked 2026-07-11) additionally document Agent Skills tiers:
repository `.agents/skills` scanned from the working directory up to the repo
root, user `$HOME/.agents/skills`, and admin `/etc/codex/skills`; `$skill-installer`
installs curated skills. The `~/.codex/skills` path below is the Codex-native
location that predates those tiers.

Personal Codex install (copy):

```bash
install_core_skills_copy "${CODEX_HOME:-$HOME/.codex}/skills"
```

Personal Codex install (symlink):

```bash
install_core_skills_symlink "${CODEX_HOME:-$HOME/.codex}/skills"
```

Validate:

```bash
find "${CODEX_HOME:-$HOME/.codex}/skills" -maxdepth 2 -name SKILL.md -print
```

Restart Codex after installing so it can pick up the new skills.

Project-shared option (copy):

```bash
install_core_skills_copy .agents/skills
```

Project-shared option (symlink):

```bash
install_core_skills_symlink .agents/skills
```

Use `.agents/skills` when you want one project-local skill location that can also be read by other Agent Skills-compatible tools. If your Codex build does not show these skills, use the Codex-native `~/.codex/skills` path.

User-scope shared option (works for every `.agents/skills`-aware host):

```bash
install_core_skills_copy "$HOME/.agents/skills"
# or
install_core_skills_symlink "$HOME/.agents/skills"
```

## Cursor

Cursor has two relevant instruction surfaces:

1. **Rules**: official, stable Cursor mechanism.
2. **Agent Skills / SKILL.md**: available in newer or Agent Skills-compatible setups, but verify in your installed Cursor build.

### Option A: Agent Skills install

Prefer the shared project location when available (copy):

```bash
install_core_skills_copy .agents/skills
```

Shared project location (symlink):

```bash
install_core_skills_symlink .agents/skills
```

Cursor-specific project location, if supported by your build (copy):

```bash
install_core_skills_copy .cursor/skills
```

Cursor-specific project location (symlink):

```bash
install_core_skills_symlink .cursor/skills
```

Validate:

```bash
find .agents/skills .cursor/skills -maxdepth 2 -name SKILL.md -print 2>/dev/null
```

Then reopen the project or restart Cursor and check the Agent/skills UI if available.

### Option B: Cursor Rules fallback

If Cursor does not discover `SKILL.md`, install a lightweight project rule that tells Cursor where the workflow skills live:

```bash
mkdir -p .cursor/rules
```

Create `.cursor/rules/teaprompt-skills.mdc`:

```markdown
---
description: Use TeaPrompt reflective workflow skills when planning, implementing, reviewing, researching, or handling high-risk work.
alwaysApply: false
---

When the user asks for reflective workflow help, inspect the relevant SKILL.md under:

@reflective-prompt-library/skills/skill-map.md

Prefer:
- reflective-dispatch for routing
- reflective-brief for goal/scope/acceptance
- reflective-spec-plan for specs and task slicing
- reflective-implement for coding
- reflective-minimality as a gate before implementation
- reflective-review for review
- reflective-research for docs/research
- reflective-risk for high-risk gates
- reflective-handoff-retro for handoff and retros
```

This is not a native skill install, but it preserves the workflow behavior in Cursor's official Rules system.

## Antigravity CLI / Antigravity IDE

Antigravity CLI replaces consumer Gemini CLI access; this guide retired its Gemini CLI section on 2026-09-05. The [Google transition announcement](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/) distinguishes free/Google AI Pro/Ultra users from supported enterprise and paid-API Gemini CLI access. Current [Agent Skills docs](https://antigravity.google/docs/skills), checked 2026-10-01, distinguish CLI and desktop/IDE global locations:

| Scope | Surface | Path |
| --- | --- | --- |
| Workspace | CLI / Antigravity 2.0 / IDE | `<workspace-root>/.agents/skills/<skill-name>/SKILL.md` |
| Global | CLI | `~/.gemini/antigravity-cli/skills/<skill-name>/SKILL.md` |
| Global | Antigravity 2.0 / IDE | `~/.gemini/config/skills/<skill-name>/SKILL.md` |
| Legacy global | IDE only | `~/.gemini/antigravity/skills/<skill-name>/SKILL.md` |

Workspace install (copy):

```bash
install_core_skills_copy .agents/skills
```

Workspace install (symlink):

```bash
install_core_skills_symlink .agents/skills
```

CLI global install (copy):

```bash
install_core_skills_copy "$HOME/.gemini/antigravity-cli/skills"
```

CLI global install (symlink):

```bash
install_core_skills_symlink "$HOME/.gemini/antigravity-cli/skills"
```

Antigravity 2.0 / IDE global install (copy):

```bash
install_core_skills_copy "$HOME/.gemini/config/skills"
```

Antigravity 2.0 / IDE global install (symlink):

```bash
install_core_skills_symlink "$HOME/.gemini/config/skills"
```

Validate:

```bash
find .agents/skills "$HOME/.gemini/antigravity-cli/skills" "$HOME/.gemini/config/skills" "$HOME/.gemini/antigravity/skills" -maxdepth 2 -name SKILL.md -print 2>/dev/null
```

Historical local check (macOS, 2026-09-05): `agy --version` returned 1.1.27 and `~/.gemini/antigravity/skills` held installed skills. That observation is not current CLI discovery proof; the locations above were refreshed from official docs, not a new live host installation.

In the CLI, invoke a skill with its generated `/<skill-name>` slash command. In the standalone IDE, inspect skills in **Customizations** in the agent side panel.

If skills do not appear, restart the IDE/CLI session and confirm the project root is the workspace root Antigravity opened.

## OpenCode

OpenCode discovers skills from several locations:

| Scope | Path |
| --- | --- |
| Project OpenCode | `.opencode/skills/<skill-name>/SKILL.md` |
| Global OpenCode | `~/.config/opencode/skills/<skill-name>/SKILL.md` |
| Project Claude-compatible | `.claude/skills/<skill-name>/SKILL.md` |
| Global Claude-compatible | `~/.claude/skills/<skill-name>/SKILL.md` |
| Project Agent-compatible | `.agents/skills/<skill-name>/SKILL.md` |
| Global Agent-compatible | `~/.agents/skills/<skill-name>/SKILL.md` |

Project install (copy):

```bash
install_core_skills_copy .opencode/skills
```

Project install (symlink):

```bash
install_core_skills_symlink .opencode/skills
```

Global install (copy):

```bash
install_core_skills_copy "$HOME/.config/opencode/skills"
```

Global install (symlink):

```bash
install_core_skills_symlink "$HOME/.config/opencode/skills"
```

Shared project install (copy):

```bash
install_core_skills_copy .agents/skills
```

Shared project install (symlink):

```bash
install_core_skills_symlink .agents/skills
```

OpenCode also reads Claude-compatible paths. Symlink there if you rely on that discovery mode:

```bash
install_core_skills_symlink .claude/skills
```

Validate:

```bash
find .opencode/skills ~/.config/opencode/skills .agents/skills -maxdepth 2 -name SKILL.md -print 2>/dev/null
```

In OpenCode:

```text
/skills
```

or ask the agent to list available skills.

## Symlink Development Mode

For active development in this repo, symlinks keep `.claude/skills`, `.agents/skills`, or `.cursor/skills` pointed at `reflective-prompt-library/skills/` so edits to `SKILL.md` are picked up without re-copying.

Copy is safer for teammates and CI; some hosts do not follow symlinks consistently.

From the TeaPrompt repository root:

```bash
install_core_skills_symlink .agents/skills
# Optional:
install_domain_packs_symlink .agents/skills
```

Symlink into another project that vendors TeaPrompt as a submodule or sibling checkout:

```bash
TEAPROMPT=/path/to/teaPrompt
PROJECT=/path/to/your-app
SOURCE="$TEAPROMPT/reflective-prompt-library/skills"
install_core_skills_symlink "$PROJECT/.agents/skills" "$SOURCE"
# Optional:
install_domain_packs_symlink "$PROJECT/.agents/skills" "$SOURCE"
```

Use symlink installs only for your own workspace, not as the default team install.

## Troubleshooting Checklist

1. Confirm the path is `<skills-root>/<skill-name>/SKILL.md`.
2. Confirm the file is named exactly `SKILL.md`.
3. Confirm frontmatter contains at least:
   ```yaml
   ---
   name: reflective-brief
   description: ...
   ---
   ```
4. Confirm the skill folder name matches the `name` value.
5. Restart the host if it does not watch newly created skill roots.
6. Ask the host to list available skills.
7. If a skill triggers too often, make the `description` narrower.
8. If a skill never triggers, make the `description` more explicit and include likely user phrases.
9. Validate spec conformance: `python3 reflective-prompt-library/plans/validate_links.py`
   in this repo, or the reference tool (`pip install skills-ref`, then
   `agentskills validate <skill-dir>`). Only `name`, `description`, `license`,
   `compatibility`, `metadata`, and `allowed-tools` are spec-valid top-level
   frontmatter fields; TeaPrompt's governance fields live under `metadata:`.

## Security Notes

- Treat third-party skills as executable operational instructions, not passive docs.
- Read `SKILL.md` before installing.
- Avoid installing huge skill packs globally; prefer a small project-local set.
- Do not grant tool permissions or hooks unless the skill genuinely needs them.
- Keep high-risk workflows behind `reflective-risk`.

### Enforcing TeaPrompt's review gates host-side

TeaPrompt skills declare intent via `metadata.human_review_required`; that
metadata does not itself create a host approval gate. When installing
`reflective-risk`, `flow-loop-harness`, `agent-governance-scaffold`,
`governed-delivery`, `headless-agent-cli-contract`, `arm-blinded-eval-harness`, or
`golden-benchmark-runner` (all `human_review_required: true`), the following
host controls can restrict implicit skill invocation:

| Host | Mechanism |
| --- | --- |
| Claude Code | add `disable-model-invocation: true` to your installed copy so only explicit `/skill-name` runs it |
| Codex | `agents/openai.yaml` with `policy.allow_implicit_invocation: false` |

Invocation control is not per-action authorization or acceptance. Explicitly
invoking a skill does not approve every action it describes or accept its result.
Configure the host's action permissions and required human checkpoints
separately; review the evidence before accepting the result. The table documents
host features, not a guarantee that a configured host enforces TeaPrompt's review
requirements. TeaPrompt cannot verify or enforce those controls.

## Sources

- Agent Skills specification: https://agentskills.io/specification
- Claude Code skills docs: https://code.claude.com/docs/en/skills
- Codex skills docs: https://learn.chatgpt.com/docs/build-skills
- OpenAI skills repository: https://github.com/openai/skills
- Google Antigravity skills docs: https://antigravity.google/docs/skills
- Google Gemini CLI transition announcement: https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/
- OpenCode skills docs: https://opencode.ai/docs/skills
- Cursor rules docs: https://docs.cursor.com/en/context
- GitHub CLI `gh skill install`: https://cli.github.com/manual/gh_skill_install
