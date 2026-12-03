#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
GUIDE_PATH="$REPO_ROOT/reflective-prompt-library/SKILL_INSTALLATION.md"

DEST=""
MODE="copy"
GIT_REF="HEAD"
SKILLS_PREFIX="reflective-prompt-library/skills"
SOURCE_DIR=""
WITH_PACKS=0
WITH_EXAMPLES=0

usage() {
  cat <<'EOF'
Usage: scripts/install-skills.sh --dest DIR [OPTIONS]

Install TeaPrompt skills using the canonical helpers defined in
reflective-prompt-library/SKILL_INSTALLATION.md.

Options:
  --dest DIR       Destination skills directory (required)
  --mode MODE      Install mode: copy (default), symlink, or pinned
  --ref REF        Git revision for --mode pinned (default: HEAD)
  --packs          Also install registered optional domain packs
  --examples       Also install companion examples/ directory
  --source DIR     Override source directory for copy or symlink mode
  -h, --help       Show this help message
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --dest)
      [ "$#" -ge 2 ] || { echo "error: --dest requires an argument" >&2; exit 1; }
      DEST="$2"
      shift 2
      ;;
    --mode)
      [ "$#" -ge 2 ] || { echo "error: --mode requires an argument" >&2; exit 1; }
      MODE="$2"
      shift 2
      ;;
    --ref)
      [ "$#" -ge 2 ] || { echo "error: --ref requires an argument" >&2; exit 1; }
      GIT_REF="$2"
      shift 2
      ;;
    --source)
      [ "$#" -ge 2 ] && [ -n "$2" ] || { echo "error: --source requires a directory" >&2; exit 1; }
      SOURCE_DIR="$2"
      shift 2
      ;;
    --packs)
      WITH_PACKS=1
      shift
      ;;
    --examples)
      WITH_EXAMPLES=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "error: unknown option: $1" >&2
      usage >&2
      exit 1
      ;;
  esac
done

if [ -z "$DEST" ]; then
  echo "error: --dest is required" >&2
  usage >&2
  exit 1
fi

case "$MODE" in
  copy|symlink|pinned) ;;
  *)
    echo "error: invalid --mode '$MODE' (expected copy, symlink, or pinned)" >&2
    exit 1
    ;;
esac

if [ "$MODE" = "pinned" ] && [ -n "$SOURCE_DIR" ]; then
  echo "error: --source is not supported in pinned mode; use --ref" >&2
  exit 1
fi
SOURCE_DIR="${SOURCE_DIR:-$REPO_ROOT/$SKILLS_PREFIX}"
case "$DEST" in
  /*) ;;
  *) DEST="$(pwd -P)/$DEST" ;;
esac

if [ ! -f "$GUIDE_PATH" ]; then
  echo "error: missing install guide: $GUIDE_PATH" >&2
  exit 1
fi

HELPERS_CODE="$(
  awk '
    /^## Install helpers$/ { in_section = 1; next }
    in_section && /^## / { in_section = 0 }
    in_section && /^```bash$/ { in_block = 1; buf = ""; next }
    in_block && /^```$/ {
      in_block = 0
      if (buf ~ /install_core_skills_copy\(\)/) {
        printf "%s", buf
        exit
      }
      next
    }
    in_block { buf = buf $0 "\n" }
  ' "$GUIDE_PATH"
)"

if [ -z "$HELPERS_CODE" ]; then
  echo "error: could not extract install helpers from $GUIDE_PATH" >&2
  exit 1
fi

# Evaluate the single-source-of-truth helpers from SKILL_INSTALLATION.md.
eval "$HELPERS_CODE"

if [ "$MODE" = "copy" ]; then
  install_core_skills_copy "$DEST" "$SOURCE_DIR"
  if [ "$WITH_PACKS" -eq 1 ]; then
    install_domain_packs_copy "$DEST" "$SOURCE_DIR"
  fi
  if [ "$WITH_EXAMPLES" -eq 1 ]; then
    install_skill_examples_copy "$DEST" "$SOURCE_DIR"
  fi
elif [ "$MODE" = "symlink" ]; then
  install_core_skills_symlink "$DEST" "$SOURCE_DIR"
  if [ "$WITH_PACKS" -eq 1 ]; then
    install_domain_packs_symlink "$DEST" "$SOURCE_DIR"
  fi
  if [ "$WITH_EXAMPLES" -eq 1 ]; then
    install_skill_examples_symlink "$DEST" "$SOURCE_DIR"
  fi
else
  if ! commit="$(git -C "$REPO_ROOT" rev-parse --verify --quiet --end-of-options "$GIT_REF^{commit}")"; then
    echo "error: cannot resolve revision to a commit: $GIT_REF" >&2
    exit 1
  fi
  if ! paths="$(git -C "$REPO_ROOT" ls-tree -r --name-only "$commit:$SKILLS_PREFIX")"; then
    echo "error: cannot enumerate skills at $commit" >&2
    exit 1
  fi

  entries=()
  found_core=0
  while IFS= read -r path; do
    case "$path" in
      */SKILL.md) name="${path%/SKILL.md}" ;;
      *) continue ;;
    esac
    case "$name" in
      ""|*/*|examples) continue ;;
      reflective-*) found_core=1 ;;
      *) [ "$WITH_PACKS" -eq 1 ] || continue ;;
    esac
    entries+=("$name")
  done <<< "$paths"
  if [ "$found_core" -eq 0 ]; then
    echo "error: no core skills found at $commit" >&2
    exit 1
  fi
  if [ "$WITH_EXAMPLES" -eq 1 ]; then
    entries+=("examples")
  fi
  (cd "$REPO_ROOT" && install_skills_pinned "$DEST" "$commit" "${entries[@]}")
fi
