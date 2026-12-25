#!/usr/bin/env bash
set -euo pipefail

# Install google-ai-2026-skills into local Agent Skills directories.
# Usage:
#   ./scripts/install.sh --target agents|antigravity|claude|codex [--copy] [--dry-run]

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS_DIR="$REPO_ROOT/skills"

TARGET="agents"
MODE="symlink"
DRY_RUN=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --target)
      TARGET="${2:-}"
      shift 2
      ;;
    --copy)
      MODE="copy"
      shift
      ;;
    --dry-run)
      DRY_RUN=1
      shift
      ;;
    -h|--help)
      echo "Usage: $0 --target <agents|antigravity|claude|codex> [--copy] [--dry-run]"
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      exit 1
      ;;
  esac
done

case "$TARGET" in
  agents)      DEST="$HOME/.agents/skills" ;;
  antigravity) DEST="$HOME/.gemini/config/skills" ;;
  claude)      DEST="$HOME/.claude/skills" ;;
  codex)       DEST="$HOME/.codex/skills" ;;
  *)
    echo "Invalid --target '$TARGET'. Expected one of: agents, antigravity, claude, codex" >&2
    exit 1
    ;;
esac

echo "Installing skills from $SKILLS_DIR -> $DEST (mode=$MODE, dry_run=$DRY_RUN)"
if [[ "$DRY_RUN" -eq 0 ]]; then
  mkdir -p "$DEST"
fi

count=0
for skill_path in "$SKILLS_DIR"/*; do
  [[ -d "$skill_path" && -f "$skill_path/SKILL.md" ]] || continue
  skill_name="$(basename "$skill_path")"
  target_path="$DEST/$skill_name"
  if [[ "$DRY_RUN" -eq 1 ]]; then
    echo "  [dry-run] $MODE: $skill_path -> $target_path"
  else
    rm -rf "$target_path"
    if [[ "$MODE" == "symlink" ]]; then
      ln -s "$skill_path" "$target_path"
    else
      cp -R "$skill_path" "$target_path"
    fi
    echo "  installed: $skill_name -> $target_path"
  fi
  count=$((count + 1))
done

echo "Done ($count skills)."
